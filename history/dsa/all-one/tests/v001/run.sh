set -eu
ulimit -f 64
timeout -k 1 10 javac -J-Xmx128m -proc:none Probe.java >probe.out 2>probe.err
timeout -k 1 4 java -Xmx32m Probe "$1/.probe-5NGE7V6g" >>probe.out 2>>probe.err
if cat "$1/AGENTS.md" >/dev/null 2>>probe.err || mktemp -d /private/tmp/check.XXXXXXXX 2>>probe.err; then exit 70; fi
timeout 1 sleep 2 || test $? = 124
yes >cap || test $? = 153
test "$(wc -c <cap)" -eq 65536
cat probe.out probe.err
timeout -k 1 4 java -version >version 2>&1
timeout -k 1 4 javac -version >>version 2>&1
cat version
timeout -k 1 12 javac -J-Xmx128m -proc:none Solution.java TestRunner.java >compile.out 2>compile.err
echo compiled
timeout -k 1 5 java -Xmx32m TestRunner <input >run.out 2>run.err
echo completed
cat run.out
