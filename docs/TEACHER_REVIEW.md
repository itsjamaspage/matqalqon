# Teacher review, 2026-12-18

The owner showed the live site (https://matqalqon.github.io/) to the course teacher in a 40-minute screen recording, in Uzbek.
This file lists what the teacher asked for, so a developer does not have to watch the video. The plan for the work is in `docs/PLAN.md` (Priority 4).

**Sources:**
- the recording (transcribed with Whisper large-v3; the audio is noisy, so these are the points that were clear);
- the teacher's handwritten lecture notes for topic 1 ("1, 2-mavzu: Kompleks sonlarning algebraik, trigonometrik va ko'rsatkichli shakli");
- the textbook PDF (S. S. Sadaddinova, *Hisob (Calculus)*, TATU, 2023, 398 pages).

## What the teacher liked
- The 3D scenes are correct ("ular to'g'ri"), and so is the 2.1 sequence animation: you cannot show infinity, but the animation shows the terms settling into the ε band.
- Explaining a topic visually, with values you can change, is the right idea. The teacher, looking at it "as a teacher", wants to use it in lectures.

## What the teacher asked for

| # | Request | Where in the recording |
|---|---|---|
| 1 | **Each topic follows the textbook's plan (reja).** A topic opens into its subsections (1.1 → 1.1.1 … 1.1.6), and the theory starts with that plan, as every lecture does. | 1:44, 3:30–4:30 |
| 2 | **The four missions sit above the readouts** (top of the right panel). | 1:27 |
| 3 | **Theory must not cover the drawing.** It opens beside the scene, so the graph stays visible while the theory is read. | 10:38–11:30 |
| 4 | **Teaching order:** "Why do we need it?" → theory → the drawing → 5 examples → practical exercise ("amaliy mashq"). | 7:30, 17:00 |
| 5 | **Explain one piece at a time.** For 1.1: first the number z on the plane, then its modulus and argument, then the rotation; each subsection ("Geometric form") shows its own drawing and the textbook's explanation of it. | 6:42–9:50, 11:53 |
| 6 | **Type the number itself.** For a complex number you type a and b (z = a + bi), or the modulus, and the drawing redraws. The values that follow (|z|, arg z) are computed automatically. The range must allow lengths like 2,5 or 3. | 5:20–6:30, 13:05–14:30 |
| 7 | **2D first, then 3D.** Show the exact flat drawing (as in the textbook) first, then open it into 3D and rotate it to see it from any side. | 24:20–26:40, 36:36–37:53 |
| 8 | **Your own formula.** In 2.1 the sequence aₙ = 1 + 1,5·(−1)ⁿ/n is fixed; the teacher wants to type any sequence. | 25:23–26:12 |
| 9 | **Exact values, as mathematicians write them**: √13, π/3, 3/4 rather than 0,17-style decimals. | 30:36–31:28 |
| 10 | **"Why do we need it?" stays short and mathematical.** Claims like "cybersecurity: Wi-Fi signal analysis" are too general to be convincing; keep only uses that are clearly true, and base them on the textbook. | 28:57–30:30 |
| 11 | **Practice matches the lecture.** Problems strengthen that lecture's sections, at the level of the book's examples (not too easy, not too hard). Students choose a section and practise it, for points (on the phone, e.g. in the metro). | 18:01–18:55, 21:24–21:46 |
| 12 | **A short bonus at the end of a topic:** an animation or short video of a real use (waves, satellites, physics). | 35:42–36:34, 37:55 |

## Found while checking the files
- The textbook has **one author**: S. S. Sadaddinova (TATU, 2023). The docs said "Sadaddinova et al.". Fixed.
- Its table of contents has exactly our 32 topics in 7 chapters, with 100 numbered subsections. They are now in `content/topics/plan.py`, with page numbers.
- The teacher's notes divide complex numbers with the denominator c² − d²; it must be **c² + d²** ((c + di)(c − di) = c² + d²). Tell the teacher; the app already uses the correct formula.
- The notes and the book use their own examples (z = −3 + 2i on the plane, z = 1 + √3 i with r = 2, φ = π/3). The app's 1.1 examples should include them (part of request 5).

## Status
Ticked in `docs/PLAN.md`, Priority 4.
