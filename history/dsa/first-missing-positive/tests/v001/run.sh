set -eu
ulimit -f 64
timeout -k 1 15 javac -J-Xmx128m -proc:none Probe.java >probe.out 2>probe.err
timeout -k 1 5 java -Xmx32m Probe "$1/.probe-xcW3d1aN" >>probe.out 2>>probe.err
cat probe.out
if cat "$1/AGENTS.md" >/dev/null; then exit 2; fi
if mkdir /private/tmp/test-xcW3d1aN; then exit 3; fi
timeout -k 1 1 sleep 3 || test "$?" = 124
timeout -k 1 2 yes >limit || test "$?" = 153
test "$(wc -c <limit)" -eq 65536
echo "probe checks passed"
date -u +%FT%TZ >start
rc=0
timeout -k 1 15 javac -J-Xmx128m -proc:none Solution.java TestRunner.java >compile.out 2>compile.err || rc=$?
echo "$rc" >compile.rc
test "$rc" = 0
rc=0
timeout -k 1 5 java -Xmx32m TestRunner <cases.in >run.out 2>run.err || rc=$?
echo "$rc" >run.rc
date -u +%FT%TZ >end
exit "$rc"
