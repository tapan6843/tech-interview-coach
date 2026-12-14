# macOS sandbox verification

The actual Codex CLI was 0.174.0-alpha.17 on Darwin arm64 with Amazon Corretto 21.0.13.1. Inside the default managed shell, `codex sandbox -P :read-only -- /usr/bin/true` exited 71 with a Seatbelt application error. The same launcher via the terminal approval mechanism returned 0. Only the sandbox launcher received that approval.

Use a fresh physical scratch path outside the project. Stage Probe.java there and pick a nonexistent disposable target name in the project. The probe uses CREATE_NEW; an existing target invalidates the test. Define the restricted profile using the skill's execution instructions. The bounded probe commands in that profile were:

```sh
ulimit -f 64
timeout -k 1 15 javac -J-Xmx128m -proc:none Probe.java >compile.out 2>compile.err
timeout -k 1 5 java -Xmx32m Probe "$project_probe_path" >probe.out 2>probe.err
```

Observed scratch write allowed, repository write denied, outbound socket denied. Reading the project's AGENTS.md and creating a sibling scratch directory outside the write root were separately denied. An ordinary localhost connection refusal would not pass the socket probe. The transcript in ../fixtures/max-index/tests/v001/execution.txt also records the timeout and file-size probes.

During final verification a root-deny profile allowing only selected system/JDK directories failed to launch (exit 134). A profile retaining system reads but denying the entire /Users tree compiled and ran the Java probe successfully. Apply the latter protection on this Mac. A new platform or permission profile needs its own verification.
