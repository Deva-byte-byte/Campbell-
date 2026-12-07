#!/usr/bin/env bash
# Source words excluding reference lists. Usage: tools/srcwords.sh A-B A-B ...  (PDF page ranges, one per chapter)
F="/root/.claude/uploads/a60b7d0c-0232-5ccb-afd9-29652aba0483/4bb83b7b-5_6190759340694050997_2.pdf"; tot=0
for r in "$@"; do a=${r%-*}; b=${r#*-}
  n=$(pdftotext -f $a -l $b "$F" - 2>/dev/null | awk 'BEGIN{IGNORECASE=1} /^ *(REFERENCES|BIBLIOGRAPHY|SUGGESTED READING|FURTHER READING) *$/{stop=1} !stop' | wc -w); tot=$((tot+n)); done
echo $tot
