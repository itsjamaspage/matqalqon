# Roadmap and open items

## From the teacher (priority)
1. **Problem generator:** 10–20 new practice problems per topic, different every time, of the same type as the class problems. They should include all 10 rows of the integral table, not just 3. The teacher wants:
   - a mix of multiple choice (easy) and typed answers (harder);
   - answers checked by a CAS;
   - students aiming for grades 4–5 to have enough practice.
   
   Approach: per-topic generator functions with random parameters. Verify them offline with SymPy across many seeds, then ship as JS generators or a pre-generated JSON bank of about 500 problems.
2. **Same order everywhere:** why it's needed → theory → examples → practice. This is done. The teacher said "change it" once but did not say how, so ask again.
3. **Teacher material:** the teacher may send lecture notes and typical problems; align examples and practice with them.
4. **Locks on the website:** Supabase upgrade (LOCKS.md).

## Product
- Typing your own function f(x) in the derivative, Riemann sum, Taylor and solid-of-revolution scenes, with a safe expression parser (math.js) and CAS-free numeric checks.
- PWA (manifest + service worker) so the website installs and works offline. This could replace the APK.
- Teacher dashboard: which topics students opened, quiz results (needs a backend and consent).
- Accessibility: keyboard focus on 3D handles, higher-contrast theme for projectors.

## Quality
- The teacher checks the history texts (`more*.py`) against the textbook.
- First CI build of the APK and a real-phone test of voice and the photo picker.
- CI: run tests on pull requests; screenshot diffs of the 32 scenes.
- Split `src/legacy/template.html` into modules once the 3D app fully replaces the old home screen.
