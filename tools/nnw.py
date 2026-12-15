#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
# Copyright (c) 2026, Digital Antiquities, LLC
# Portions derived from noweb, Copyright (c) 1989-2018, Norman Ramsey,
# used under the BSD 2-Clause License. Both licenses are at the end of
# this file, so the file can be copied into a project on its own.
"""nnw (not now web): noweb's weave and tangle in one Python file.

nnw reads noweb (.nw) literate programs and writes what noweb's own
programs write, byte for byte:

    nnw weave -delay [-index] FILE      noweave -latex -delay [-index]
    nnw tangle [-Rname] [-tK] FILE...   notangle
    nnw roots FILE...                   noroots
    nnw check FILE...                   undefined and cyclic chunks

The weaver is a port of noweb 2.13's pipeline, kept as noweb's four
stages: markup | finduses | noidx -delay | totex -delay. The tangler
is noweb's nt stage written over the same markup. noweb is Norman
Ramsey's; see NOTICE. nnw uses only the Python standard library, so
it can be copied into a project as one file.
"""

from __future__ import annotations

__version__ = "0.1.0"

import re

__all__ = ["weave", "tangle", "roots", "check", "markup", "finduses",
           "noidx", "totex", "main"]

_C_SPACE = " \t\n\v\f\r"          # isspace() in the C locale
_ICON_EOL = re.compile("\r\n|\r|\n")


def _c_lines(stream):
    """fgets(): each line keeps its newline; only the last may lack one."""
    parts = stream.split("\n")
    last = parts.pop()
    lines = [p + "\n" for p in parts]
    if last:
        lines.append(last)
    return lines


def _icon_lines(stream):
    """Icon read(): CR LF, a lone CR and LF all end a line."""
    parts = _ICON_EOL.split(stream)
    if parts and parts[-1] == "":
        parts.pop()
    return parts


def _expand_tabs(line, tabsize=8):
    # tabsize 0 leaves tabs alone, which is notangle -t.
    if not tabsize or "\t" not in line:
        return line
    out = []
    width = 0
    for ch in line:
        if ch == "\t":
            n = tabsize - width % tabsize
            out.append(" " * n)
            width += n
        else:
            out.append(ch)
            width += 1
    return "".join(out)


def _find_escaped(s, i, search, escape):
    """Index of the first unescaped `search` at or after i, or -1."""
    first = search[0]
    first_escape = escape[0]
    n = len(s)
    while True:
        while i < n and s[i] != first and s[i] != first_escape:
            i += 1
        if i >= n:
            return -1
        if s.startswith(escape, i):
            i += len(escape)
            continue
        if s.startswith(search, i):
            return i
        i += 1


def _starts_code(line):
    if _find_escaped(line, 0, "<<", "@<<") != 0:
        return False
    end = _find_escaped(line, 2, ">>", "@>>")
    if end < 0:
        return False
    tail = end + 2
    if tail >= len(line) or line[tail] != "=":
        return False
    return all(ch in _C_SPACE for ch in line[tail + 1:])


def _modname(line):
    start = _find_escaped(line, 0, "<<", "@<<") + 2
    end = _find_escaped(line, start, ">>", "@>>")
    return line[start:end][:254]


def _starts_doc(line):
    return line[:1] == "@" and (len(line) == 1 or line[1] in _C_SPACE)


def _first_doc_line(line):
    if len(line) > 1 and line[1] != "\n":
        return line[2:]
    return line[1:]


def _split_c_space(s):
    words = []
    i, n = 0, len(s)
    while i < n:
        while i < n and s[i] in _C_SPACE:
            i += 1
        j = i
        while j < n and s[j] not in _C_SPACE:
            j += 1
        if j > i:
            words.append(s[i:j])
        i = j
    return words


def markup(text, filename, tabsize=8, messages=None):
    """markup.nw: a .nw file to noweb's pipeline representation."""
    out = []
    emit = out.append
    if messages is None:
        messages = []
    errorlevel = 0          # noweb's: 0 normal, 1 warning, 2 error
    state = "docs"          # "docs", "code", or "codeindex"
    quoting = False
    count = 0
    lineno = 0
    last_open_quote = -1
    missing_newline = False

    def errorat(where, level, msg):
        nonlocal errorlevel
        messages.append("%s:%d: %s" % (filename, where, msg))
        errorlevel = max(errorlevel, level)

    def close_quote():
        if quoting:
            errorat(last_open_quote, 1, "open quote `[[' never closed")
        return False

    def pair(name, value=None):
        if value is None:
            emit("@%s\n" % name)
        elif value.endswith("\n"):
            emit("@%s %s@nl\n" % (name, value))
        else:
            emit("@%s %s\n" % (name, value))

    def mark(begin_or_end):
        kind = "docs" if state == "docs" else "code"
        emit("@%s %s %d\n" % (begin_or_end, kind, count))

    pair("file", filename)
    mark("begin")
    for raw in _c_lines(text):
        nul = raw.find("\0")
        if nul >= 0:
            raw = raw[:nul]
        line = _expand_tabs(raw, tabsize)
        if line == "":
            continue
        lineno += 1
        missing_newline = line[-1] != "\n"
        if _starts_code(line):
            quoting = close_quote()
            mark("end")
            count += 1
            state = "code"
            mark("begin")
            pair("defn", _modname(line))
            pair("nl")
            continue
        if line.startswith("@ %def "):
            for ident in _split_c_space(line[7:]):
                emit("@index defn %s\n" % ident)
            emit("@index nl\n")
            if state == "code":
                state = "codeindex"
            continue
        if _starts_doc(line) or state == "codeindex":
            quoting = close_quote()
            mark("end")
            count += 1
            state = "docs"
            mark("begin")
            if _starts_doc(line):
                line = _first_doc_line(line)
        quoting, opened, unescaped = _scan(line, state == "code", quoting,
                                           pair)
        if opened:
            last_open_quote = lineno
        for _ in range(unescaped):
            errorat(lineno, 2, "unescaped << in documentation chunk")
    quoting = close_quote()
    if missing_newline:
        pair("nl")
    mark("end")
    if errorlevel:
        emit("@fatal markup an unspecified error occurred\n")
    return "".join(out)


def _scan(line, in_code, quoting, pair):
    """markup.nw's goto-driven scanner, one label per state.

    Returns (quoting, opened a quote, count of unescaped << in docs).
    """
    s = line + "\0"
    t = 0
    buf = []
    opened = False
    unescaped = 0

    def flush():
        if buf:
            pair("text", "".join(buf))
            buf.clear()

    c = s[t]
    t += 1
    if c == "@" and s[t] == "@":
        buf.append("@")
        t += 1
        c = s[t]
        t += 1
    st = "c" if (in_code or quoting) else "t"
    while True:
        if st == "t":
            if c == "@":
                st = "at"
            elif c == "<":
                st = "la"
            elif c == "[":
                st = "ls"
            elif c == "\0":
                flush()
                return quoting, opened, unescaped
            else:
                buf.append(c)
            c = s[t]
            t += 1
            continue
        if st == "at":
            if c == "<":
                st = "atla"
            elif c == "[":
                st = "atls"
            elif c == ">":
                st = "atra"
            elif c == "]":
                st = "atrs"
            else:
                buf.append("@")
                st = "t"
                continue
            c = s[t]
            t += 1
            continue
        if st in ("atls", "atla", "atrs", "atra"):
            one = {"atls": "[", "atla": "<", "atrs": "]", "atra": ">"}[st]
            if c == one:
                buf.append(one + one)
                c = s[t]
                t += 1
            else:
                buf.append("@" + one)
            st = "t"
            continue
        if st == "la":
            if c == "<":
                unescaped += 1
                buf.append("<<")
                c = s[t]
                t += 1
            else:
                buf.append("<")
            st = "t"
            continue
        if st == "ls":
            if c == "[":
                flush()
                quoting = opened = True
                pair("quote")
                c = s[t]
                t += 1
                st = "c"
                continue
            buf.append("[")
            st = "t"
            continue
        if st == "c":
            if c == "]" and quoting:
                st = "crs"
            elif c == "<":
                st = "cla"
            elif c == "@":
                st = "cat"
            elif c == "\0":
                flush()
                return quoting, opened, unescaped
            else:
                buf.append(c)
            c = s[t]
            t += 1
            continue
        if st == "cat":
            if c == "<":
                st = "catla"
            elif c == ">":
                st = "catra"
            else:
                buf.append("@")
                st = "c"
                continue
            c = s[t]
            t += 1
            continue
        if st in ("catla", "catra"):
            one = "<" if st == "catla" else ">"
            if c == one:
                buf.append(one + one)
                c = s[t]
                t += 1
            else:
                buf.append("@" + one)
            st = "c"
            continue
        if st == "crs":
            if c == "]":
                c = s[t]
                t += 1
                st = "ce"
                continue
            buf.append("]")
            st = "c"
            continue
        if st == "ce":
            if c == "]":
                buf.append(c)
                c = s[t]
                t += 1
                continue
            quoting = False
            flush()
            pair("endquote")
            st = "t"
            continue
        if st == "cla":
            if c == "<":
                flush()
                c = s[t]
                t += 1
                st = "u"
                continue
            buf.append("<")
            st = "c"
            continue
        if st == "u":
            if c == "[":
                buf.append(c)
                c = s[t]
                t += 1
                st = "uls"
                continue
            if c == "]" and quoting:
                c = s[t]
                t += 1
                st = "urs"
                continue
            if c == ">":
                c = s[t]
                t += 1
                st = "ura"
                continue
            if c == "\0":
                buf.insert(0, "<<")
                st = "c"
                continue
            buf.append(c)
            c = s[t]
            t += 1
            continue
        if st == "urs":
            if c == "]":
                buf.insert(0, "<<")
                c = s[t]
                t += 1
                st = "ce"
                continue
            buf.append("]")
            st = "u"
            continue
        if st == "uls":
            if c == "[":
                buf.append(c)
                c = s[t]
                t += 1
                st = "uc"
                continue
            st = "u"
            continue
        if st == "uc":
            if c == "]":
                buf.append(c)
                c = s[t]
                t += 1
                st = "ucrs"
                continue
            if c == "\0":
                buf.insert(0, "<<")
                st = "c"
                continue
            buf.append(c)
            c = s[t]
            t += 1
            continue
        if st == "ucrs":
            if c == "]":
                buf.append(c)
                c = s[t]
                t += 1
                st = "uce"
                continue
            st = "uc"
            continue
        if st == "uce":
            if c == "]":
                buf.append(c)
                c = s[t]
                t += 1
                continue
            st = "u"
            continue
        if st == "ura":
            if c == ">":
                pair("use", "".join(buf))
                buf.clear()
                c = s[t]
                t += 1
                st = "c"
                continue
            buf.append(">")
            st = "u"
            continue
        raise AssertionError(st)


_ALPHANUM = frozenset(
    "_'@ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789#")
_SYMBOLS = frozenset("!%^&*-+:=|~<>./?`")


class _Node:
    __slots__ = ("output", "moves", "fail")

    def __init__(self):
        self.output = []
        self.moves = {}
        self.fail = None


class _Recognizer:
    """recognize.nw: an Aho-Corasick machine with the same output order."""

    def __init__(self):
        self.root = {}          # first character -> depth-1 node
        self.depths = {}        # depth -> nodes, in creation order

    def add_ident(self, ident):
        if not ident:
            return
        q = self.root.get(ident[0])
        if q is None:
            q = self.root[ident[0]] = _Node()
            self.depths.setdefault(1, []).append(q)
        depth = 2
        for c in ident[1:]:
            new = q.moves.get(c)
            if new is None:
                new = q.moves[c] = _Node()
                self.depths.setdefault(depth, []).append(new)
            q = new
            depth += 1
        if not q.output:
            q.output = [ident]

    def stop_adding(self):
        for depth in sorted(self.depths):
            for g in self.depths[depth]:
                for a, s in g.moves.items():
                    state = g.fail
                    while state is not None and a not in state.moves:
                        state = state.fail
                    if state is not None:
                        s.fail = state.moves[a]
                    else:
                        s.fail = self.root.get(a)
                    if s.fail is not None:
                        for name in s.fail.output:
                            s.output.insert(0, name)

    def search(self, text, callback):
        state = None
        root = self.root
        for i, c in enumerate(text):
            while state is not None and c not in state.moves:
                state = state.fail
            state = state.moves[c] if state is not None else root.get(c)
            if state is not None and state.output:
                current = i + 1
                for name in list(state.output):
                    if not _reject_match(name, text, current):
                        callback(name, current - len(name))


def _reject_match(ident, text, current):
    first = ident[0]
    last = ident[-1]
    nxt = text[current] if current < len(text) else ""
    start = current - len(ident) - 1
    prev = text[start] if start >= 0 else ""
    if prev and first in _ALPHANUM and prev in _ALPHANUM:
        return True
    if nxt and last in _ALPHANUM and nxt in _ALPHANUM:
        return True
    if prev and first in _SYMBOLS and prev in _SYMBOLS:
        return True
    if nxt and last in _SYMBOLS and nxt in _SYMBOLS:
        return True
    return False


def _is_keyword(line, keyword):
    if not line.startswith("@" + keyword):
        return False
    return line[len(keyword) + 1:len(keyword) + 2] in (" ", "\n", "")


def finduses(stream, showquotes=True):
    """finduses.nw: add @index use lines for identifiers in code."""
    lines = _c_lines(stream)
    rec = _Recognizer()
    for line in lines:
        if line.startswith("@index defn"):
            rec.add_ident(line.rstrip("\n")[12:])
        elif line.startswith("@index localdefn"):
            rec.add_ident(line.rstrip("\n")[17:])
        elif _is_keyword(line, "fatal"):
            return ""
    rec.stop_adding()
    out = []
    incode = False
    for line in lines:
        if line.startswith("@begin code") or (
                showquotes and _is_keyword(line, "quote")):
            incode = True
        elif line.startswith("@end code") or _is_keyword(line, "endquote"):
            incode = False
        if not (incode and _is_keyword(line, "text")):
            out.append(line)
            continue
        pos = 6                 # just past "@text "

        def use(ident, instance):
            nonlocal pos
            if pos < instance:
                out.append("@text %s\n" % line[pos:instance])
                pos = instance
            out.append("@index use %s\n" % ident)
            end = instance + len(ident)
            if pos < end:
                out.append("@text %s\n" % line[pos:end])
                pos = end

        rec.search(line, use)
        rest = line[pos:]
        if rest and rest[0] != "\n":
            out.append("@text " + rest)
    return "".join(out)


_CODES = ("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
          "abcdefghijklmnopqrstuvwxyz")


def _alphacode(n):
    if n < 0:
        return "-" + _alphacode(-n)
    if n >= len(_CODES):
        return _alphacode(n // len(_CODES)) + _alphacode(n % len(_CODES))
    return _CODES[n]


def _crc_table():
    poly = 0xF5000000
    table = []
    for i in range(256):
        total = 0
        for j in range(7, -1, -1):
            if i & (1 << j):
                total ^= poly >> j
        table.append(total)
    return table


_CRC_TABLE = _crc_table()


def _crc(s):
    total = 0
    for ch in s:
        total = (total >> 8) ^ _CRC_TABLE[(total ^ ord(ch)) & 255]
    return total


_LOWER = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                       "abcdefghijklmnopqrstuvwxyz")


def _alphasort(items):
    return sorted(items, key=lambda s: s.translate(_LOWER) + "\n" + s)


def _keyword_split(line):
    """noidx's apply(): "@name arg" -> (name, arg or None)."""
    sp = line.find(" ")
    if sp < 0:
        return line[1:], None
    return line[1:sp], line[sp + 1:]


def _index_split(arg):
    sp = arg.find(" ")
    if sp < 0:
        return arg, None
    return arg[:sp], arg[sp + 1:]


def _strip_extra_uses(udlist):
    old = list(udlist)
    new = []
    while old:
        item = old.pop(0)
        if item.startswith("use ") and (
                "defn " + item[4:] in old or "defn " + item[4:] in new):
            continue
        if item.startswith(("defn ", "use ")):
            if not (new and new[-1] == item):
                new.append(item)
    return new


class _Noidx:
    """noidx.nw with -delay (and without -docanchor)."""

    def __init__(self, delay):
        self.delay = delay
        self.lines = []
        self.out = []
        self.curfile = "standard input?"
        self.lastbeginarg = "never any chunks?"
        self.allchunks = set()
        self.allidents = set()
        self.defanchors = {}
        self.uses = {}
        self.anchorlabel = {}
        self.indexanchorlabel = {}
        self.chunkud = {}
        self.indexud = {}
        self.idtable = {}
        self.keycounts = {}
        self.defcounts = {}
        self.docscount = 0
        self.lastdefnlabel = None
        self.thisusecount = 0
        self.lastanchorlabel = None
        self.wrote_trailers = False
        self.chunks_logged = False
        self.index_logged = False

    def uniqueid(self, name):
        if name not in self.idtable:
            key = _alphacode(_crc(name))
            self.keycounts[key] = self.keycounts.get(key, 0) + 1
            self.idtable[name] = key
            if self.keycounts[key] > 1:
                self.idtable[name] += "." + _alphacode(self.keycounts[key])
        return self.idtable[name]

    def newdefnlabel(self, arg):
        self.defanchors.setdefault(arg, [])
        k = self.curfile + "-" + self.uniqueid(arg)
        self.defcounts[k] = self.defcounts.get(k, 0) + 1
        return "NW" + k + "-" + _alphacode(self.defcounts[k])

    def newdocslabel(self):
        self.docscount += 1
        return "NWD" + self.curfile + "-" + _alphacode(self.docscount)

    @staticmethod
    def addlabel(tbl, arg, label):
        lst = tbl.setdefault(arg, [])
        if not (lst and lst[-1] == label):
            lst.append(label)

    @staticmethod
    def addud(udlist, name, arg, label):
        lst = udlist.setdefault(arg, [])
        s = name + " " + label
        if not (lst and lst[-1] == s):
            lst.append(s)

    def slipin(self, s):
        last = self.lines.pop()
        self.lines.append(s)
        self.lines.append(last)

    def pass1(self, name, arg):
        if name == "file":
            self.curfile = self.uniqueid(arg)
        elif name == "begin":
            self.lastbeginarg = arg
        elif name == "end":
            self.lastanchorlabel = None
        elif name == "defn":
            self.allchunks.add(arg)
            self.lastdefnlabel = self.newdefnlabel(arg)
            self.slipin("@xref label " + self.lastdefnlabel)
            if self.lastanchorlabel is None:
                self.lastanchorlabel = self.lastdefnlabel
            self.anchorlabel.setdefault(arg, self.lastanchorlabel)
            self.addlabel(self.defanchors, arg, self.lastanchorlabel)
            self.addud(self.chunkud, "defn", arg, self.lastanchorlabel)
            self.thisusecount = 0
        elif name == "use":
            if self.lastbeginarg.startswith("code "):
                self.allchunks.add(arg)
                self.thisusecount += 1
                self.slipin("@xref label %s-u%d"
                            % (self.lastdefnlabel, self.thisusecount))
                self.addlabel(self.uses, arg, self.lastanchorlabel)
                self.addud(self.chunkud, "use", arg, self.lastanchorlabel)
        elif name == "index":
            kind, ident = _index_split(arg)
            if kind == "use":
                self.allidents.add(ident)
                if self.lastanchorlabel is not None:
                    self.addud(self.indexud, "use", ident,
                               self.lastanchorlabel)
            elif kind in ("defn", "localdefn"):
                self.allidents.add(ident)
                label = self.lastanchorlabel
                if label is None:
                    label = self.newdocslabel()
                    self.slipin("@xref label " + label)
                self.addud(self.indexud, "defn", ident, label)
                self.indexanchorlabel.setdefault(ident, label)
                self.slipin("@xref ref " + label)

    def write(self, s):
        self.out.append(s)

    def echo(self, name, arg):
        self.out.append("@" + name if arg is None else "@" + name + " " + arg)

    def pass2(self, name, arg):
        if name == "begin":
            if self.delay and self.lastbeginarg == arg:
                self.trailers()
            self.echo(name, arg)
            self.thesedefns = set()
            self.theseuses = set()
            self.thischunk = None
        elif name == "defn":
            self.thischunk = arg
            self.write("@xref ref " + self.anchorlabel[arg])
            self.echo(name, arg)
            self.chunk_xrefs(arg)
        elif name == "end":
            if arg is not None and arg.startswith("code"):
                self.index_xrefs()
            self.echo(name, arg)
        elif name == "use":
            self.write("@xref ref " + _or(self.anchorlabel.get(arg),
                                          "nw@notdef"))
            self.echo(name, arg)
        elif name == "index":
            kind, ident = _index_split(arg)
            if kind in ("defn", "localdefn"):
                self.thesedefns.add(ident)
            elif kind == "use":
                self.theseuses.add(ident)
                if self.indexanchorlabel.get(ident) is not None:
                    self.write("@xref ref " + self.indexanchorlabel[ident])
            self.echo("index " + kind, ident)
        elif name == "text" and self.thischunk is None \
                and arg == "<nowebchunks>":
            self.lognowebchunks()
        elif name == "text" and self.thischunk is None \
                and arg == "<nowebindex>":
            self.lognowebindex()
        elif name == "fatal":
            self.echo(name, arg)
            raise _Fatal(arg)
        elif name == "trailer":
            self.trailers()
            self.echo(name, arg)
        else:
            self.echo(name, arg)

    def chunk_xrefs(self, chunk):
        n = self.defout[chunk] = self.defout.get(chunk, 0) + 1
        anchors = self.defanchors[chunk]
        if n >= 2:
            self.write("@xref prevdef " + anchors[n - 2])
        if n < len(anchors):
            self.write("@xref nextdef " + anchors[n])
        if n != 1:
            return
        if len(anchors) > 1:
            self.write("@xref begindefs")
            for a in anchors[1:]:
                self.write("@xref defitem " + a)
            self.write("@xref enddefs")
        if chunk in self.uses:
            self.write("@xref beginuses")
            for u in self.uses[chunk]:
                self.write("@xref useitem " + u)
            self.write("@xref enduses")
        else:
            self.write("@xref notused " + chunk)

    def index_xrefs(self):
        self.theseuses -= self.thesedefns
        if self.thesedefns:
            self.write("@index begindefs")
            for i in _alphasort(self.thesedefns):
                for u in self.indexud.get(i, ()):
                    if u.startswith("use "):
                        self.write("@index isused " + u[4:])
                self.write("@index defitem " + i)
            self.write("@index enddefs")
        if self.theseuses:
            self.write("@index beginuses")
            for i in _alphasort(self.theseuses):
                for d in self.indexud.get(i, ()):
                    if d.startswith("defn "):
                        self.write("@index isdefined " + d[5:])
                self.write("@index useitem " + i)
            self.write("@index enduses")

    def trailers(self):
        if not self.wrote_trailers:
            self.wrote_trailers = True
            self.write("@nl")
            self.write("@nl")
            self.lognowebchunks()
            self.lognowebindex()

    def lognowebchunks(self):
        if self.chunks_logged:
            return
        self.chunks_logged = True
        self.write("@xref beginchunks")
        for name in _alphasort(self.allchunks):
            self.write("@xref chunkbegin %s %s"
                       % (_or(self.anchorlabel.get(name), "nw@notdef"), name))
            for item in self.chunkud.get(name, ()):
                self.write("@xref chunk" + item)
            self.write("@xref chunkend")
        self.write("@xref endchunks")

    def lognowebindex(self):
        if self.index_logged:
            return
        self.index_logged = True
        self.write("@index beginindex")
        for name in _alphasort(self.allidents):
            self.write("@index entrybegin %s %s"
                       % (_or(self.indexanchorlabel.get(name), "nw@notdef"),
                          name))
            for item in _strip_extra_uses(self.indexud.get(name, ())):
                self.write("@index entry" + item)
            self.write("@index entryend")
        self.write("@index endindex")

    def run(self, stream):
        for line in _icon_lines(stream):
            self.lines.append(line)
            if line.startswith("@"):
                self.pass1(*_keyword_split(line))
        self.thesedefns = set()
        self.theseuses = set()
        self.thischunk = None
        self.defout = {}
        try:
            for line in self.lines:
                if line.startswith("@"):
                    self.pass2(*_keyword_split(line))
            self.trailers()
        except _Fatal:
            pass
        return "".join(line + "\n" for line in self.out)


class _Fatal(Exception):
    """An @fatal line: the Icon stages stop where they are."""


def _or(value, default):
    return default if value is None else value



def noidx(stream, delay=True):
    """noidx.nw: add cross-reference labels, chunk list and index."""
    return _Noidx(delay).run(stream)


_TEXLITERAL = str.maketrans({
    "\\": "{\\nwbackslash}", "{": "{\\nwlbrace}", "}": "{\\nwrbrace}",
    "$": "{\\$}", "&": "{\\&}", "#": "{\\#}", "^": "{\\char94}",
    "_": "{\\_}", "%": "{\\%}", "~": "{\\char126}", " ": "\\ ",
})
_ESCAPE = str.maketrans({"{": "\\{", "}": "\\}", "\\": "\\\\"})
_INDEXLABEL = str.maketrans({
    " ": ":sp", "#": ":has", "$": ":do", "%": ":pe", "&": ":am",
    ",": ":com", ":": ":col", "\\": ":bs", "^": ":hat", "_": ":un",
    "{": ":lb", "}": ":rb", "~": ":ti",
})
_GENERATED = ("% ===> this file was generated automatically by noweave"
              " --- better not edit it")


def _texliteral(s):
    return s.translate(_TEXLITERAL)


def _indexlabel(s):
    return s.translate(_INDEXLABEL)


def _label2tag(label):
    return "{\\nwtagstyle{}\\subpageref{" + label + "}}"


def _convquotes(s):
    r = []
    i = 0
    while True:
        j = s.find("[[", i)
        if j < 0:
            break
        r.append(s[i:j])
        i = j + 2
        k = s.find("]]", i)
        if k < 0:
            raise _Fatal("impossible missing ]]")
        r.append("\\code{}" + _texliteral(s[i:k]))
        m = k
        while m < len(s) and s[m] == "]":
            m += 1
        r.append(s[k:m - 2])
        i = m
        r.append("\\edoc{}")
    r.append(s[i:])
    return "".join(r)


class _Totex:
    """totex.nw, one method per keyword."""

    def __init__(self, delay, noindex, messages):
        self.delay = delay
        self.noindex = noindex
        self.messages = messages
        self.out = []
        self.first_write = True
        self.warned = set()
        self.text = 1
        self.code = self.quoting = None
        self.lastindexref = None
        self.lastxreflabel = self.lastxrefref = None
        self.pendinguses = self.pendingprev = self.pendingnext = None
        self.defitems = self.useitems = self.notused = None
        self.thischunk = self.lastdefnlabel = self.filename = None
        self.defns = {}
        self.useitemstab = {}
        self.ulist = []

    def writes(self, *args):
        self.out.extend(args)

    def write(self, *args):
        self.out.extend(args)
        if self.first_write:
            self.first_write = False
            self.out.append(_GENERATED)
        self.out.append("\n")

    def errwrite(self, msg):
        if self.first_write:
            self.first_write = False
            msg += _GENERATED
        self.messages.append(msg)

    def warn_unknown(self, tag, rest):
        if tag not in self.warned:
            self.warned.add(tag)
            self.errwrite("Warning: unrecognized escape @%s %s" % (tag, rest))

    def unknown(self, family, x):
        cut = len(x)
        for sep in " \t":
            k = x.find(sep)
            if 0 <= k < cut:
                cut = k
        self.warn_unknown(family + x[:cut], x[cut:])

    def dumpitems(self, items, cs):
        if items:
            self.writes("\\", cs, "{")
            for item in items:
                self.writes("\\\\{", item, "}")
            self.writes("}")

    def flush_chunk_xrefs(self):
        self.dumpitems(self.defitems, "nwalsodefined")
        self.dumpitems(self.useitems, "nwused")
        if self.notused is not None:
            self.writes("\\nwnotused{", self.notused, "}")
        self.defitems, self.useitems, self.notused = [], [], None

    def tag(self, label):
        return "" if label is None else "~" + _label2tag(label)

    def forget_labels(self):
        self.lastxreflabel = self.lastxrefref = None

    def run(self, stream):
        try:
            for line in _icon_lines(stream):
                self.line(line)
            self.write()
        except _Fatal:
            pass
        return "".join(self.out)

    def line(self, line):
        for prefix, whole, method in self.LINE_TABLE:
            if line == prefix if whole else line.startswith(prefix):
                method(self, line[len(prefix):])
                return
        if line.startswith("@"):
            tag, _, rest = line[1:].partition(" ")
            self.warn_unknown(tag, rest)
        else:
            self.errwrite("Botched line in noweb pipeline: " + line)

    def do_text(self, body):
        self.text += len(body)
        ref = None if self.noindex else self.lastindexref
        if self.quoting is not None:
            body = _texliteral(body)
            if ref is not None:
                body = "\\nwlinkedidentq{" + body + "}{" + ref + "}"
        elif self.code is not None:
            body = body.translate(_ESCAPE)
            if ref is not None:
                body = "\\nwlinkedidentc{" + body + "}{" + ref + "}"
        self.writes(body)
        self.lastindexref = None

    def do_nl(self, _):
        if self.code is None:
            if self.text == 0:
                self.writes("\\nwdocspar")
            self.text = 1
        if self.quoting is not None:
            self.writes("\\nwnewline")
        if (self.pendinguses is not None or self.pendingprev is not None
                or self.pendingnext is not None):
            self.writes("\\nwstartdeflinemarkup")
            if self.pendinguses is not None:
                self.dumpitems(self.useitems, "nwusesondefline")
            if self.pendingprev is not None or self.pendingnext is not None:
                self.writes("\\nwprevnextdefs{",
                            _or(self.pendingprev, "\\relax"), "}{",
                            _or(self.pendingnext, "\\relax"), "}")
            self.writes("\\nwenddeflinemarkup")
            self.pendinguses = self.pendingprev = self.pendingnext = None
        self.write()

    def do_begin_code(self, rest):
        self.code = 1
        self.writes("\\nwbegincode{", rest, "}")
        self.defitems, self.useitems, self.notused = [], [], None

    def do_end_code(self, _):
        self.flush_chunk_xrefs()
        self.code = None
        self.writes("\\nwendcode{}")
        self.lastdefnlabel = self.pendingprev = self.pendingnext = None

    def do_defn(self, name):
        if self.lastxreflabel is not None:
            self.writes("\\sublabel{", self.lastxreflabel, "}")
            self.writes("\\nwmargintag{", _label2tag(self.lastxreflabel), "}")
        self.thischunk = name
        self.writes("\\moddef{", _convquotes(name), self.tag(self.lastxrefref),
                    "}\\", self.defns.get(name, ""), "endmoddef")
        if self.useitemstab.get(name) is not None:
            self.useitems = self.useitemstab[name]
        self.pendinguses = 1
        self.lastdefnlabel = self.lastxreflabel
        self.forget_labels()
        self.defns[name] = "plus"

    def do_begin_docs(self, rest):
        if self.delay and rest.startswith("0"):
            return
        self.text = 0
        self.writes("\\nwbegindocs{", rest, "}")

    def do_end_docs(self, rest):
        if self.delay and rest.startswith("0"):
            self.writes("\\nwfilename{", _or(self.filename, ""), "}")
            self.delay = False
        else:
            self.writes("\\nwenddocs{}")

    def do_use(self, name):
        self.writes("\\LA{}", _convquotes(name), self.tag(self.lastxrefref),
                    "\\RA{}")
        self.forget_labels()

    def do_quote(self, _):
        self.quoting = 1
        self.writes("{\\Tt{}")

    def do_endquote(self, _):
        self.quoting = None
        self.writes("\\nwendquote}")

    def do_file(self, name):
        self.filename = name
        self.forget_labels()
        if not self.delay:
            self.writes("\\nwfilename{", name, "}")

    def do_line(self, _):
        pass

    def do_literal(self, rest):
        self.writes(rest)

    def do_header_latex(self, options):
        self.writes("\\documentclass{article}\\usepackage{noweb}"
                    "\\pagestyle{noweb}\\noweboptions{", options,
                    "}\\begin{document}")

    def do_header_tex(self, _):
        self.writes("\\input nwmac ")

    def do_trailer_latex(self, _):
        self.write("\\end{document}")

    def do_trailer_tex(self, _):
        self.write("\\bye")

    def do_fatal(self, rest):
        raise _Fatal(rest)

    def do_xref(self, x):
        key, sep, rest = x.partition(" ")
        method = (self.XREF_ARG if sep else self.XREF_BARE).get(key)
        if method is None:
            self.unknown("xref ", x)
        else:
            method(self, rest)

    def do_index(self, x):
        key, sep, rest = x.partition(" ")
        method = (self.INDEX_ARG if sep else self.INDEX_BARE).get(key)
        if method is None:
            self.unknown("index ", x)
        elif key == "nl" or not self.noindex:
            method(self, rest)

    LINE_TABLE = [
        ("@text ", False, do_text),
        ("@nl", True, do_nl),
        ("@begin code ", False, do_begin_code),
        ("@end code ", False, do_end_code),
        ("@defn ", False, do_defn),
        ("@begin docs ", False, do_begin_docs),
        ("@end docs ", False, do_end_docs),
        ("@use ", False, do_use),
        ("@xref ", False, do_xref),
        ("@index ", False, do_index),
        ("@quote", True, do_quote),
        ("@endquote", True, do_endquote),
        ("@file ", False, do_file),
        ("@line ", False, do_line),
        ("@literal ", False, do_literal),
        ("@header latex ", False, do_header_latex),
        ("@header tex ", False, do_header_tex),
        ("@trailer latex", True, do_trailer_latex),
        ("@trailer tex", True, do_trailer_tex),
        ("@fatal ", False, do_fatal),
    ]

    def nothing(self, _):
        pass

    def xr_label(self, rest):
        self.lastxreflabel = rest

    def xr_ref(self, rest):
        self.lastxrefref = rest

    def xr_defitem(self, rest):
        self.defitems.append(rest)

    def xr_beginuses(self, _):
        self.useitems = []

    def xr_useitem(self, rest):
        self.useitems.append(rest)

    def xr_enduses(self, _):
        self.useitemstab[self.thischunk] = self.useitems

    def xr_notused(self, rest):
        self.notused = rest

    def xr_nextdef(self, rest):
        self.pendingnext = rest

    def xr_prevdef(self, rest):
        self.pendingprev = rest

    def xr_chunkbegin(self, rest):
        label, _, name = rest.partition(" ")
        self.writes("\\nwixlogsorted{c}{{", _convquotes(name), "}{",
                    label, "}{")

    def xr_chunkuse(self, rest):
        self.writes("\\nwixu{", rest, "}")

    def xr_chunkdefn(self, rest):
        self.writes("\\nwixd{", rest, "}")

    def xr_chunkend(self, _):
        self.write("}}%")

    XREF_BARE = {"begindefs": nothing, "enddefs": nothing,
                 "beginuses": xr_beginuses, "enduses": xr_enduses,
                 "beginchunks": nothing, "chunkend": xr_chunkend,
                 "endchunks": nothing}
    XREF_ARG = {"label": xr_label, "ref": xr_ref, "defitem": xr_defitem,
                "useitem": xr_useitem, "notused": xr_notused,
                "nextdef": xr_nextdef, "prevdef": xr_prevdef,
                "chunkbegin": xr_chunkbegin, "chunkuse": xr_chunkuse,
                "chunkdefn": xr_chunkdefn}

    def ix_nl(self, _):
        self.write("\\eatline" if self.code is not None else "%")

    def ix_defn(self, name):
        if self.lastxreflabel is not None:
            self.writes("\\nosublabel{", self.lastxreflabel, "}")
        if self.lastxrefref is not None:
            self.writes("\\nwindexdefn{\\nwixident{", _texliteral(name),
                        "}}{", _indexlabel(name), "}{", self.lastxrefref, "}")
        self.forget_labels()

    def ix_use(self, name):
        if self.code is None and self.quoting is None:
            if self.lastxreflabel is not None:
                self.writes("\\protect\\nosublabel{", self.lastxreflabel, "}")
            if self.lastxrefref is not None:
                self.writes("\\protect\\nwindexuse{\\nwixident{",
                            _texliteral(name), "}}{", _indexlabel(name),
                            "}{", self.lastxrefref, "}")
        self.lastindexref = self.lastxrefref
        self.forget_labels()

    def ix_begindefs(self, _):
        self.flush_chunk_xrefs()
        self.writes("\\nwidentdefs{")

    def ix_item(self, ident):
        self.writes("\\\\{{\\nwixident{", _texliteral(ident), "}}{",
                    _indexlabel(ident), "}}")

    def ix_close(self, _):
        self.writes("}")

    def ix_beginuses(self, _):
        self.flush_chunk_xrefs()
        self.writes("\\nwidentuses{")
        self.ulist = []

    def ix_useitem(self, ident):
        self.ix_item(ident)
        self.ulist.append(ident)

    def ix_enduses(self, _):
        self.writes("}")
        if self.lastdefnlabel is not None:
            for ident in self.ulist:
                self.writes("\\nwindexuse{\\nwixident{", _texliteral(ident),
                            "}}{", _indexlabel(ident), "}{",
                            self.lastdefnlabel, "}")

    def ix_entrybegin(self, rest):
        name = rest.partition(" ")[2]
        self.write("\\nwixlogsorted{i}{{\\nwixident{", _texliteral(name),
                   "}}{", _indexlabel(name), "}}%")

    INDEX_BARE = {"nl": ix_nl, "begindefs": ix_begindefs, "enddefs": ix_close,
                  "beginuses": ix_beginuses, "enduses": ix_enduses,
                  "beginindex": nothing, "entryend": nothing,
                  "endindex": nothing}
    INDEX_ARG = {"defn": ix_defn, "localdefn": ix_defn, "use": ix_use,
                 "isused": nothing, "defitem": ix_item, "isdefined": nothing,
                 "useitem": ix_useitem, "entrybegin": ix_entrybegin,
                 "entryuse": nothing, "entrydefn": nothing}


def totex(stream, delay=True, noindex=False, messages=None):
    """totex.nw: noweb's pipeline representation to LaTeX."""
    if messages is None:
        messages = []
    return _Totex(delay, noindex, messages).run(stream)


def weave(text: str, filename: str, delay: bool = True,
          index: bool = True, messages: list | None = None) -> str:
    """Return what ``noweave -delay -index FILENAME`` writes to stdout.

    `filename` is the name as typed on the command line; it appears in
    \\nwfilename and in every cross-reference label.
    """
    if messages is None:
        messages = []
    raw = text.encode("utf-8", "surrogateescape").decode("latin-1")
    name = filename.encode("utf-8", "surrogateescape").decode("latin-1")
    stream = markup(raw, name, messages=messages)
    if index:
        stream = finduses(stream)
        stream = noidx(stream, delay=delay)
    woven = totex(stream, delay=delay, noindex=not index, messages=messages)
    return woven.encode("latin-1").decode("utf-8", "surrogateescape")


# ===================================================================
# Tangling: noweb's nt stage, over the pipeline that markup writes.
# ===================================================================

class _Chunks:
    """Code chunks from one or more markup pipelines.

    Each chunk is a list of lines, and each line is a list of parts:
    ("text", s) or ("use", name). Definitions with the same name are
    joined in the order they appear, across files.
    """

    def __init__(self):
        self.lines = {}          # name -> list of lines
        self.order = []          # names in order of first definition
        self.used = set()        # names that some code chunk uses

    def add(self, pipeline):
        current = None
        line = None
        in_code = False
        skip_nl = False
        for raw in pipeline.split("\n"):
            if not raw.startswith("@"):
                continue
            key, _, value = raw[1:].partition(" ")
            if key == "defn" and value.endswith("@nl"):
                value = value[:-3]
            if key == "begin":
                in_code = value.startswith("code ")
                current = None
            elif key == "end":
                if current is not None and line:
                    self.lines[current].append(line)
                current = None
                line = None
                in_code = False
            elif in_code and key == "defn":
                current = value
                if current not in self.lines:
                    self.lines[current] = []
                    self.order.append(current)
                line = []
                skip_nl = True
            elif current is None:
                continue
            elif key == "nl":
                if skip_nl:
                    skip_nl = False
                    continue
                self.lines[current].append(line)
                line = []
            elif key == "text":
                line.append(("text", value))
            elif key == "use":
                line.append(("use", value))
                self.used.add(value)


class TangleError(Exception):
    """A tangle problem. status is notangle's exit status."""

    def __init__(self, message, status):
        super().__init__(message)
        self.status = status


def _column(text, start, tabsize):
    col = start
    for ch in text:
        col = col + tabsize - col % tabsize if ch == "\t" and tabsize else col + 1
    return col


def _indent(col, tabsize):
    if tabsize:
        return "\t" * (col // tabsize) + " " * (col % tabsize)
    return " " * col


def _tangle_chunks(chunks, root, tabsize, messages):
    if root not in chunks.lines:
        raise TangleError("The root module <<%s>> was not defined." % root, 3)
    out = []
    state = {"pending": None, "status": 0}

    def flush():
        if state["pending"] is not None:
            out.append(_indent(state["pending"], tabsize))
            state["pending"] = None

    # A use's indentation is its column in the source line, the way nt
    # counts it: an earlier use on the line is as wide as <<name>>, not
    # as wide as what it expanded to.
    def emit_lines(name, indent, stack):
        lines = chunks.lines[name]
        for k, line in enumerate(lines):
            if k:
                out.append("\n")
                state["pending"] = indent if indent else None
            col = indent
            for kind, value in line:
                if kind == "text":
                    if value:
                        flush()
                        out.append(value)
                        col = _column(value, col, tabsize)
                    continue
                flush()
                if value in stack:
                    cycle = stack[stack.index(value):] + (value,)
                    messages.append("Cyclic code chunks: "
                                    + " -> ".join("<<%s>>" % c for c in cycle))
                    state["status"] = 2
                elif value not in chunks.lines:
                    messages.append("undefined chunk name: <<%s>>" % value)
                    state["status"] = 2
                else:
                    emit_lines(value, col, stack + (value,))
                col += len("<<%s>>" % value)

    emit_lines(root, 0, (root,))
    if chunks.lines[root]:
        out.append("\n")
    return "".join(out), state["status"]


def _load(sources, tabsize, messages, strict=True):
    """Chunks from every source. markup reports any problem, even an
    unclosed [[, with a @fatal line; notangle then writes nothing."""
    chunks = _Chunks()
    for text, filename in sources:
        raw = text.encode("utf-8", "surrogateescape").decode("latin-1")
        name = filename.encode("utf-8", "surrogateescape").decode("latin-1")
        pipeline = markup(raw, name, tabsize=tabsize, messages=messages)
        if strict and pipeline.endswith("\n") and "\n@fatal " in "\n" + pipeline:
            raise TangleError("\n".join(messages), 1)
        chunks.add(pipeline)
    return chunks


def tangle(sources, root="*", tabsize=8, messages=None):
    """Return (text, status) as notangle -Rroot writes and exits.

    sources is a list of (text, filename) pairs, read in order, as
    notangle reads its files. Tabs expand to spaces every tabsize
    columns, which is notangle's default. Problems are appended to
    messages. A missing root raises TangleError with status 3.
    """
    if messages is None:
        messages = []
    chunks = _load(sources, tabsize, messages)
    text, status = _tangle_chunks(chunks, root, 0, messages)
    return (text.encode("latin-1").decode("utf-8", "surrogateescape"),
            status)


def tangle_tabs(sources, root="*", tabs=8, messages=None):
    """notangle -tK: keep tabs, and indent with tabs every K columns."""
    if messages is None:
        messages = []
    chunks = _load(sources, 0, messages)
    text, status = _tangle_chunks(chunks, root, tabs, messages)
    return (text.encode("latin-1").decode("utf-8", "surrogateescape"),
            status)


def roots(sources, messages=None):
    """noroots: chunks no other chunk uses, in order of definition.
    Like noroots, it lists them even when markup complains."""
    chunks = _load(sources, 8, [] if messages is None else messages,
                   strict=False)
    return [n for n in chunks.order if n not in chunks.used]


def check(sources):
    """Problems a tangle would hit, one message each: undefined
    chunks and cycles, for every root."""
    messages = []
    chunks = _load(sources, 8, messages)
    for name in chunks.order:
        if name not in chunks.used:
            _tangle_chunks(chunks, name, 0, messages)
    return list(dict.fromkeys(messages))


# ===================================================================
# Command line.
# ===================================================================

_USAGE = """\
usage: nnw weave -delay [-latex] [-index] FILE
       nnw tangle [-Rname ...] [-t | -tK] FILE...
       nnw roots FILE...
       nnw check FILE...
       nnw --version"""


def _read(path):
    if path == "-":
        import sys
        return sys.stdin.buffer.read().decode("utf-8", "surrogateescape")
    with open(path, encoding="utf-8", errors="surrogateescape",
              newline="") as fh:
        return fh.read()


def _write(text):
    import sys
    sys.stdout.buffer.write(text.encode("utf-8", "surrogateescape"))


def _cmd_weave(args, err):
    delay = index = False
    files = []
    for a in args:
        if a == "-delay":
            delay = True
        elif a == "-index":
            index = True
        elif a == "-latex":
            pass
        elif a.startswith("-") and a != "-":
            err("nnw weave: %s is not supported; nnw weaves LaTeX with "
                "-delay, as noweave -latex -delay does" % a)
            return 2
        else:
            files.append(a)
    if not delay:
        err("nnw weave: give -delay. nnw writes what noweave -delay writes; "
            "the document's own first chunk is the LaTeX preamble.")
        return 2
    if len(files) != 1:
        err("nnw weave: give exactly one file")
        return 2
    messages = []
    out = weave(_read(files[0]), files[0], delay=True, index=index,
                messages=messages)
    _write(out)
    for m in messages:
        err(m)
    return 1 if messages else 0


def _cmd_tangle(args, err):
    rootnames = []
    tabs = None
    files = []
    for a in args:
        if a.startswith("-R") and len(a) > 2:
            rootnames.append(a[2:])
        elif a == "-t":
            pass                  # notangle reads a bare -t as the default
        elif a.startswith("-t") and a[2:].isdigit():
            tabs = int(a[2:])
        elif a.startswith("-") and a != "-":
            err("nnw tangle: %s is not supported" % a)
            return 2
        else:
            files.append(a)
    sources = [(_read(f), f) for f in (files or ["-"])]
    status = 0
    for root in rootnames or ["*"]:
        messages = []
        try:
            if tabs:
                text, st = tangle_tabs(sources, root, tabs, messages)
            else:
                text, st = tangle(sources, root, 8, messages)
        except TangleError as e:
            err(str(e))
            return e.status
        _write(text)
        for m in dict.fromkeys(messages):
            err(m)
        status = max(status, st)
    return status


def main(argv=None):
    import sys
    argv = sys.argv[1:] if argv is None else argv

    def err(msg):
        print(msg, file=sys.stderr)

    if not argv or argv[0] in ("-h", "--help", "help"):
        print(_USAGE)
        return 0 if argv else 2
    cmd, args = argv[0], argv[1:]
    if cmd == "--version":
        print("nnw " + __version__)
        return 0
    if cmd == "weave":
        return _cmd_weave(args, err)
    if cmd == "tangle":
        return _cmd_tangle(args, err)
    if cmd in ("roots", "check"):
        if not args:
            err("nnw %s: give one or more files" % cmd)
            return 2
        sources = [(_read(f), f) for f in args]
        try:
            if cmd == "roots":
                messages = []
                names = roots(sources, messages)
                for m in messages:
                    err(m)
                for name in names:
                    _write("<<%s>>\n" % name)
                return 0
            problems = check(sources)
        except TangleError as e:
            err(str(e))
            return e.status
        for m in problems:
            err(m)
        return 1 if problems else 0
    err(_USAGE)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())


# ===================================================================
# Licenses
# ===================================================================
#
# nnw: BSD 2-Clause License
#
# Copyright (c) 2026, Digital Antiquities, LLC
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# * Redistributions of source code must retain the above copyright notice, this
#   list of conditions and the following disclaimer.
#
# * Redistributions in binary form must reproduce the above copyright notice,
#   this list of conditions and the following disclaimer in the documentation
#   and/or other materials provided with the distribution.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
# FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
# DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
# OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
#
#
# noweb: BSD 2-Clause License
#
# Copyright (c) 1989-2018, Norman Ramsey
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# * Redistributions of source code must retain the above copyright notice, this
#   list of conditions and the following disclaimer.
#
# * Redistributions in binary form must reproduce the above copyright notice,
#   this list of conditions and the following disclaimer in the documentation
#   and/or other materials provided with the distribution.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
# FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
# DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
# OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
