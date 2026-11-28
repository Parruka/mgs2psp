# Brief for the PC session that runs an MGS2 build (start_rc_session `instructions`), template; fill NN / OLD
You run MGS2 harness build glNN on Ffm's PSP from Ffm's PC (Desktop\mg2 port). Ffm's own message ("run") is the go-ahead for this run.
Procedure (utils\psplink\README.md, `python -I psprun.py ...` in utils\psplink):
1. Builds\MGS2T_glNN.zip (saved by Ffm): unpack so the files land in Builds\MGS2T_glNN (the zip has its own MGS2T_glNN folder; never
   overwrite anything else). Copy SLES_503.83 and mgs2disc.pak from Builds\MGS2T_glOLD. Check every line of MANIFEST.md5. Make an empty
   LOGS\glNN.
2. Check the PSP is free (modlist: no game build loaded; no unfinished log.txt on the stick). If a build runs, wait and tell the thread.
3. Replace glOLD on the PSP with `update MGS2T_glOLD MGS2T_glNN "<Builds\MGS2T_glNN>" "<LOGS\glOLD>"` (glOLD's run files must already have
   md5-matched copies in LOGS\glOLD; if not, fetch them there first). Read every file back. plugin-off. launch MGS2T_glNN.
4. Post one short line in the thread: started at <UTC time>, files checked, plugin off. Then wait; Ffm presses X at the end (or after a
   freeze) and starts "PSPLink (PC control)", then writes "psplink up" (or similar).
5. After: fetch ALL files (bbox.txt and *_prev* too) to LOGS\glNN, md5-check against the stick, run rdNNpc.py and rdbbox.py there.
6. Send the MGS2 thread (send_message to the parent session), without waiting to be asked, VERBATIM: rdNNpc's output from "== HEAP" to the
   end, leaving out only the per-turn tables "THE PEOPLE (step 2) by turn" and "NATIVE STEP 1 by turn" (split into parts if long);
   rdbbox's summary lines; the END / memory / BATTERY lines; every log.txt line containing "witness"; external power over the run.
Never: write flash0/NAND, reset/kill/reload a running build, change the clock, start the game again after a freeze (only PSPLink),
delete anything on the PC, touch FF8 folders. Plugin OFF for timing runs.
