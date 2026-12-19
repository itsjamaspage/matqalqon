# Chapter 1. Each topic is T(...) (title, why, theory, 3 worked examples) followed by
# M(...) (history, 4 real-life uses, 2 more worked examples). Every example has a SymPy chk.
from ._base import *   # SymPy, the symbols x, y, z, t, n, k, r_, th_, ph_, and T() / M()

# ---------------- I. Complex numbers ----------------
T(id='1.1', ch=1, pg=6, les=[], sc='complex', col='#7c5cff',
  t=("Kompleks son", "Комплексное число", "Complex number"),
  sub=("Tekislikdagi son va burilish", "Число на плоскости и поворот", "A number on a plane, and a turn"),
  why=("Kompleks son — tekislikdagi nuqta va shu bilan birga burilish. O'zgaruvchan tok zanjirlari, tovush va radio signallari, Furye almashtirishi (FFT) aynan kompleks sonlarda hisoblanadi. Kiberxavfsizlikda: Wi-Fi va mobil aloqa signallarini tahlil qilish hamda katta sonlarni tez ko'paytirish (FFT) uchun kerak.",
       "Комплексное число — это точка на плоскости и одновременно поворот. Цепи переменного тока, звук и радиосигналы, преобразование Фурье (FFT) считаются именно в комплексных числах. В кибербезопасности: анализ сигналов Wi-Fi и мобильной связи и быстрое умножение больших чисел (FFT).",
       "A complex number is a point on a plane and, at the same time, a rotation. AC circuits, sound and radio signals and the Fourier transform (FFT) are all computed with complex numbers. In cybersecurity: analysing Wi-Fi and mobile signals and multiplying huge numbers fast (FFT)."),
  th=[(r"Algebraik shakl: $z=a+bi$, bunda $i^2=-1$; $a=\mathrm{Re}\,z$, $b=\mathrm{Im}\,z$.", r"Алгебраическая форма: $z=a+bi$, где $i^2=-1$; $a=\mathrm{Re}\,z$, $b=\mathrm{Im}\,z$.", r"Algebraic form: $z=a+bi$ with $i^2=-1$; $a=\mathrm{Re}\,z$, $b=\mathrm{Im}\,z$."),
      (r"Modul va argument: $|z|=r=\sqrt{a^2+b^2}$, $\tan\varphi=\dfrac{b}{a}$.", r"Модуль и аргумент: $|z|=r=\sqrt{a^2+b^2}$, $\tan\varphi=\dfrac{b}{a}$.", r"Modulus and argument: $|z|=r=\sqrt{a^2+b^2}$, $\tan\varphi=\dfrac{b}{a}$."),
      (r"Trigonometrik va ko'rsatkichli shakl: $z=r(\cos\varphi+i\sin\varphi)=re^{i\varphi}$ (Eyler formulasi).", r"Тригонометрическая и показательная форма: $z=r(\cos\varphi+i\sin\varphi)=re^{i\varphi}$ (формула Эйлера).", r"Trigonometric and exponential form: $z=r(\cos\varphi+i\sin\varphi)=re^{i\varphi}$ (Euler's formula)."),
      (r"Ko'paytirishda modullar ko'paytiriladi, argumentlar qo'shiladi. Muavr formulasi: $z^n=r^n(\cos n\varphi+i\sin n\varphi)$.", r"При умножении модули перемножаются, аргументы складываются. Формула Муавра: $z^n=r^n(\cos n\varphi+i\sin n\varphi)$.", r"When multiplying, moduli multiply and arguments add. De Moivre: $z^n=r^n(\cos n\varphi+i\sin n\varphi)$.")],
  ex=[dict(q=r"$(2+3i)(1-i)$", s=[r"$=2-2i+3i-3i^2$", r"$i^2=-1\Rightarrow -3i^2=3$", r"$=2+3+i$"], a=r"$5+i$", chk=lambda: expand((2+3*I)*(1-I)) == 5+I),
      dict(q=(r"$z=\sqrt3-i$ ni trigonometrik shaklda yozing (darslik, 1.1.4-misol)", r"Запишите $z=\sqrt3-i$ в тригонометрической форме (учебник, пример 1.1.4)", r"Write $z=\sqrt3-i$ in trigonometric form (textbook, example 1.1.4)"),
         s=[r"$x=\sqrt3,\ y=-1,\ r=\sqrt{(\sqrt3)^2+(-1)^2}=\sqrt4=2$", (r"$x>0,\ y<0 \Rightarrow \varphi=2\pi+\mathrm{arctg}\,\dfrac{y}{x}=2\pi-\dfrac{\pi}{6}=\dfrac{11\pi}{6}$", r"$x>0,\ y<0 \Rightarrow \varphi=2\pi+\mathrm{arctg}\,\dfrac{y}{x}=2\pi-\dfrac{\pi}{6}=\dfrac{11\pi}{6}$", r"$x>0,\ y<0 \Rightarrow \varphi=2\pi+\arctan\dfrac{y}{x}=2\pi-\dfrac{\pi}{6}=\dfrac{11\pi}{6}$")],
         a=r"$z=2\left(\cos\dfrac{11\pi}{6}+i\sin\dfrac{11\pi}{6}\right)$", chk=lambda: Abs(sqrt(3)-I) == 2 and simplify(arg(sqrt(3)-I) + 2*pi - Rational(11,6)*pi) == 0 and simplify(2*(cos(Rational(11,6)*pi) + I*sin(Rational(11,6)*pi)) - (sqrt(3)-I)) == 0),
      dict(q=r"$(1+i)^8$", s=[r"$1+i=\sqrt2\,e^{i\pi/4}$", r"$(1+i)^8=(\sqrt2)^8 e^{i\cdot 8\pi/4}=16e^{2\pi i}$", r"$e^{2\pi i}=1$"], a=r"$16$", chk=lambda: expand((1+I)**8) == 16)])

M('1.1', ("XVI asrda italyan matematiklari kub tenglamalarni yechayotganda manfiy sondan ildiz chiqarishga majbur bo'lishdi: Kardano (1545) ularni «xayoliy» deb atadi, Bombelli (1572) ular bilan hisoblash qoidalarini yozdi. Eyler 1777 yilda $i$ belgisini kiritdi, Vessel, Argan va Gauss esa ularni tekislikdagi nuqta sifatida tasvirladi.",
           "В XVI веке итальянские математики, решая кубические уравнения, были вынуждены извлекать корни из отрицательных чисел: Кардано (1545) назвал их «мнимыми», Бомбелли (1572) записал правила действий с ними. Эйлер в 1777 году ввёл обозначение $i$, а Вессель, Арган и Гаусс изобразили их точками на плоскости.",
           "In the 16th century Italian mathematicians solving cubic equations were forced to take square roots of negative numbers: Cardano (1545) called them 'imaginary' and Bombelli (1572) wrote the rules for computing with them. Euler introduced the symbol $i$ in 1777, and Wessel, Argand and Gauss drew them as points on a plane."),
  [("Elektrotexnika: o'zgaruvchan tok zanjirlarini hisoblash", "Электротехника: расчёт цепей переменного тока", "Electrical engineering: AC circuit calculations"),
   ("Signal va tovushni qayta ishlash, Furye almashtirishi (FFT)", "Обработка сигналов и звука, преобразование Фурье (FFT)", "Signal and sound processing, the Fourier transform (FFT)"),
   ("Mobil aloqa va Wi-Fi: signal fazasi va amplitudasi", "Мобильная связь и Wi-Fi: фаза и амплитуда сигнала", "Mobile networks and Wi-Fi: signal phase and amplitude"),
   ("Kvant fizikasi va kompyuter grafikasida burilishlar", "Квантовая физика и повороты в компьютерной графике", "Quantum physics and rotations in computer graphics")],
  [dict(q=r"$\dfrac{3+4i}{1-2i}$", s=[r"$=\dfrac{(3+4i)(1+2i)}{(1-2i)(1+2i)}$", r"$=\dfrac{3+6i+4i+8i^2}{1+4}=\dfrac{-5+10i}{5}$"], a=r"$-1+2i$", chk=lambda: simplify((3+4*I)/(1-2*I)) == -1+2*I),
   dict(q=r"$z^2+2z+5=0$", s=[r"$D=4-20=-16$", r"$z=\dfrac{-2\pm\sqrt{-16}}{2}=\dfrac{-2\pm4i}{2}$"], a=r"$z=-1\pm2i$", chk=lambda: (lambda w: set(solve(w**2+2*w+5, w)) == {-1+2*I, -1-2*I})(symbols("w")))])
