from sympy import *
x, y, z, t, n, k = symbols('x y z t n k', real=True)
I_ = I

CH = {
 1: ("Kompleks sonlar", "Комплексные числа", "Complex numbers"),
 2: ("Differensial hisob", "Дифференциальное исчисление", "Differential calculus"),
 3: ("Integral hisob", "Интегральное исчисление", "Integral calculus"),
 4: ("Sonli va funksional qatorlar", "Числовые и функциональные ряды", "Number and function series"),
 5: ("Ko'p o'zgaruvchili funksiyalar", "Функции многих переменных", "Functions of several variables"),
 6: ("Ikki va uch karrali integrallar", "Двойные и тройные интегралы", "Double and triple integrals"),
 7: ("Egri chiziqli va sirt integrallari", "Криволинейные и поверхностные интегралы", "Line and surface integrals"),
}

TOPICS = []
def T(**kw): TOPICS.append(kw)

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
      dict(q=(r"$z=3+4i$: $|z|$ va $\arg z$", r"$z=3+4i$: $|z|$ и $\arg z$", r"$z=3+4i$: $|z|$ and $\arg z$"), s=[r"$|z|=\sqrt{3^2+4^2}=\sqrt{25}$", r"$\tan\varphi=\frac43$"], a=r"$|z|=5,\ \varphi=\arctan\frac43\approx 53{,}13^\circ$", chk=lambda: Abs(3+4*I) == 5 and abs(float(atan(Rational(4,3))*180/pi) - 53.13) < 0.01),
      dict(q=r"$(1+i)^8$", s=[r"$1+i=\sqrt2\,e^{i\pi/4}$", r"$(1+i)^8=(\sqrt2)^8 e^{i\cdot 8\pi/4}=16e^{2\pi i}$", r"$e^{2\pi i}=1$"], a=r"$16$", chk=lambda: expand((1+I)**8) == 16)])

# ---------------- II. Differential calculus ----------------
T(id='2.1', ch=2, pg=22, les=[], sc='seq', col='#1aa58b',
  t=("Funksiya, ketma-ketlik va limit", "Функция, последовательность и предел", "Functions, sequences and limits"),
  sub=("Qiymatlar qayerga intiladi", "Куда стремятся значения", "Where the values are heading"),
  why=("Limit — qiymatlar qaysi songa yaqinlashishini ko'rsatadi. Kompyuterdagi taqribiy hisoblar (ildiz, logarifm), iteratsion algoritmlar va murakkab foiz shunga tayanadi. Kiberxavfsizlikda: algoritm kerakli aniqlikka qancha qadamda yetishini (ε uchun N) baholashda ishlatiladi.",
       "Предел показывает, к какому числу приближаются значения. На этом основаны приближённые вычисления в компьютере (корень, логарифм), итерационные алгоритмы и сложные проценты. В кибербезопасности: оценка, за сколько шагов алгоритм достигает нужной точности (N для ε).",
       "A limit shows which number the values approach. Approximate computing (roots, logarithms), iterative algorithms and compound interest rely on it. In cybersecurity: estimating how many steps an algorithm needs to reach a required accuracy (N for a given ε)."),
  th=[(r"$\lim\limits_{n\to\infty}a_n=a$, agar har qanday $\varepsilon>0$ uchun shunday $N$ topilsaki, $n>N$ da $|a_n-a|<\varepsilon$.", r"$\lim\limits_{n\to\infty}a_n=a$, если для любого $\varepsilon>0$ найдётся $N$ такое, что при $n>N$ выполнено $|a_n-a|<\varepsilon$.", r"$\lim\limits_{n\to\infty}a_n=a$ if for every $\varepsilon>0$ there is an $N$ such that $|a_n-a|<\varepsilon$ for all $n>N$."),
      (r"Yig'indi, ko'paytma va bo'linmaning limiti limitlarning yig'indisi, ko'paytmasi va bo'linmasiga teng (maxraj limiti $\ne0$).", r"Предел суммы, произведения и частного равен сумме, произведению и частному пределов (предел знаменателя $\ne0$).", r"The limit of a sum, product or quotient is the sum, product or quotient of the limits (denominator limit $\ne0$)."),
      (r"$x\to\infty$ da ratsional kasr: eng katta darajali hadlar nisbati qoladi.", r"Рациональная дробь при $x\to\infty$: остаётся отношение старших членов.", r"A rational fraction as $x\to\infty$: only the ratio of the leading terms remains."),
      (r"$\frac00$ ko'rinishida — kasrni qisqartirish yoki qo'shmaga ko'paytirish kerak.", r"Неопределённость $\frac00$ — сократить дробь или умножить на сопряжённое.", r"For $\frac00$, cancel the fraction or multiply by the conjugate.")],
  ex=[dict(q=r"$\lim\limits_{n\to\infty}\dfrac{3n^2+1}{n^2-2n}$", s=[r"$=\lim\dfrac{3+\frac1{n^2}}{1-\frac2n}$", r"$\frac1{n^2}\to0,\ \frac2n\to0$"], a=r"$3$", chk=lambda: limit((3*n**2+1)/(n**2-2*n), n, oo) == 3),
      dict(q=r"$\lim\limits_{x\to2}\dfrac{x^2-4}{x-2}$", s=[r"$\frac00$", r"$\dfrac{(x-2)(x+2)}{x-2}=x+2$", r"$x\to2:\ 2+2$"], a=r"$4$", chk=lambda: limit((x**2-4)/(x-2), x, 2) == 4),
      dict(q=r"$\lim\limits_{n\to\infty}\left(\sqrt{n^2+n}-n\right)$", s=[r"$=\dfrac{(\sqrt{n^2+n}-n)(\sqrt{n^2+n}+n)}{\sqrt{n^2+n}+n}=\dfrac{n}{\sqrt{n^2+n}+n}$", r"$=\dfrac{1}{\sqrt{1+\frac1n}+1}\to\dfrac1{1+1}$"], a=r"$\dfrac12$", chk=lambda: limit(sqrt(n**2+n)-n, n, oo) == Rational(1,2))])

T(id='2.2', ch=2, pg=40, les=[], sc='remark', col='#1aa58b',
  t=("Ajoyib limitlar", "Замечательные пределы", "Remarkable limits"),
  sub=(r"sin x / x va e soni", r"sin x / x и число e", r"sin x / x and the number e"),
  why=("Birinchi ajoyib limit kichik burchaklarda $\\sin x\\approx x$ ekanini aytadi — muhandislik, fizika va kompyuter grafikasida doim ishlatiladi. Ikkinchisi $e$ sonini beradi: uzluksiz foiz, o'sish va so'nish, entropiya. Kiberxavfsizlikda: parolning entropiyasi va kalitni topish ehtimolini hisoblashda $e$ va logarifmlar chiqadi.",
       "Первый замечательный предел говорит, что при малых углах $\\sin x\\approx x$ — это постоянно используют в инженерии, физике и компьютерной графике. Второй даёт число $e$: непрерывные проценты, рост и затухание, энтропия. В кибербезопасности: $e$ и логарифмы появляются при расчёте энтропии пароля и вероятности подбора ключа.",
       "The first remarkable limit says $\\sin x\\approx x$ for small angles, used all the time in engineering, physics and computer graphics. The second gives the number $e$: continuous interest, growth and decay, entropy. In cybersecurity: $e$ and logarithms appear when computing password entropy and the probability of guessing a key."),
  th=[(r"I ajoyib limit: $\lim\limits_{x\to0}\dfrac{\sin x}{x}=1$.", r"I замечательный предел: $\lim\limits_{x\to0}\dfrac{\sin x}{x}=1$.", r"First remarkable limit: $\lim\limits_{x\to0}\dfrac{\sin x}{x}=1$."),
      (r"II ajoyib limit: $\lim\limits_{x\to\infty}\left(1+\dfrac1x\right)^x=e\approx2{,}71828$.", r"II замечательный предел: $\lim\limits_{x\to\infty}\left(1+\dfrac1x\right)^x=e\approx2{,}71828$.", r"Second remarkable limit: $\lim\limits_{x\to\infty}\left(1+\dfrac1x\right)^x=e\approx2.71828$."),
      (r"Natijalar: $\lim\limits_{x\to0}\dfrac{\ln(1+x)}{x}=1$, $\lim\limits_{x\to0}\dfrac{e^x-1}{x}=1$.", r"Следствия: $\lim\limits_{x\to0}\dfrac{\ln(1+x)}{x}=1$, $\lim\limits_{x\to0}\dfrac{e^x-1}{x}=1$.", r"Consequences: $\lim\limits_{x\to0}\dfrac{\ln(1+x)}{x}=1$, $\lim\limits_{x\to0}\dfrac{e^x-1}{x}=1$."),
      (r"Umumiy shakl: $\lim\limits_{x\to\infty}\left(1+\dfrac kx\right)^x=e^k$.", r"Общий вид: $\lim\limits_{x\to\infty}\left(1+\dfrac kx\right)^x=e^k$.", r"General form: $\lim\limits_{x\to\infty}\left(1+\dfrac kx\right)^x=e^k$.")],
  ex=[dict(q=r"$\lim\limits_{x\to0}\dfrac{\sin5x}{x}$", s=[r"$=\lim 5\cdot\dfrac{\sin5x}{5x}$", r"$\dfrac{\sin5x}{5x}\to1$"], a=r"$5$", chk=lambda: limit(sin(5*x)/x, x, 0) == 5),
      dict(q=r"$\lim\limits_{x\to\infty}\left(1+\dfrac2x\right)^x$", s=[r"$=\lim\left[\left(1+\dfrac2x\right)^{x/2}\right]^2$", r"$\left(1+\dfrac2x\right)^{x/2}\to e$"], a=r"$e^2$", chk=lambda: limit((1+2/x)**x, x, oo) == exp(2)),
      dict(q=r"$\lim\limits_{x\to0}\dfrac{1-\cos x}{x^2}$", s=[r"$1-\cos x=2\sin^2\frac x2$", r"$=\lim\dfrac{2\sin^2\frac x2}{x^2}=\dfrac12\lim\left(\dfrac{\sin\frac x2}{\frac x2}\right)^2$"], a=r"$\dfrac12$", chk=lambda: limit((1-cos(x))/x**2, x, 0) == Rational(1,2))])

T(id='2.3', ch=2, pg=45, les=[], sc='infsmall', col='#1aa58b',
  t=("Cheksiz kichik va cheksiz katta funksiyalar", "Бесконечно малые и бесконечно большие", "Infinitesimals and infinitely large functions"),
  sub=("Kim tezroq nolga intiladi", "Кто быстрее стремится к нулю", "Who goes to zero faster"),
  why=("Cheksiz kichiklarni taqqoslash — qaysi kattalik tezroq o'zgarishini bilish. Taqribiy formulalar ($\\sin x\\approx x$, $e^x-1\\approx x$) shu yerdan keladi. Kiberxavfsizlikda: algoritm murakkabligi (O-belgi) xuddi shu g'oya — masalan, kalit uzunligi oshganda bruteforce vaqti qanchalik tez o'sishini taqqoslash.",
       "Сравнение бесконечно малых — это понимание, какая величина меняется быстрее. Отсюда приближённые формулы ($\\sin x\\approx x$, $e^x-1\\approx x$). В кибербезопасности: сложность алгоритма (O-нотация) — та же идея, например, насколько быстро растёт время перебора при увеличении длины ключа.",
       "Comparing infinitesimals tells you which quantity changes faster. Approximations like $\\sin x\\approx x$ and $e^x-1\\approx x$ come from here. In cybersecurity: algorithm complexity (big-O) is the same idea, for example how fast brute-force time grows as the key gets longer."),
  th=[(r"$\alpha(x)$ cheksiz kichik, agar $\alpha(x)\to0$. Cheksiz katta, agar $|f(x)|\to\infty$.", r"$\alpha(x)$ бесконечно малая, если $\alpha(x)\to0$. Бесконечно большая, если $|f(x)|\to\infty$.", r"$\alpha(x)$ is infinitesimal if $\alpha(x)\to0$; infinitely large if $|f(x)|\to\infty$."),
      (r"Ekvivalent: $\alpha\sim\beta$, agar $\lim\dfrac{\alpha}{\beta}=1$.", r"Эквивалентны: $\alpha\sim\beta$, если $\lim\dfrac{\alpha}{\beta}=1$.", r"Equivalent: $\alpha\sim\beta$ if $\lim\dfrac{\alpha}{\beta}=1$."),
      (r"$x\to0$ da: $\sin x\sim\tan x\sim\arcsin x\sim\ln(1+x)\sim e^x-1\sim x$; $1-\cos x\sim\dfrac{x^2}{2}$.", r"При $x\to0$: $\sin x\sim\tan x\sim\arcsin x\sim\ln(1+x)\sim e^x-1\sim x$; $1-\cos x\sim\dfrac{x^2}{2}$.", r"As $x\to0$: $\sin x\sim\tan x\sim\arcsin x\sim\ln(1+x)\sim e^x-1\sim x$; $1-\cos x\sim\dfrac{x^2}{2}$."),
      (r"Ko'paytma va bo'linmada cheksiz kichikni ekvivalentiga almashtirish mumkin.", r"В произведении и частном бесконечно малую можно заменить эквивалентной.", r"In products and quotients an infinitesimal can be replaced by an equivalent one.")],
  ex=[dict(q=r"$\lim\limits_{x\to0}\dfrac{\tan3x}{\sin5x}$", s=[r"$\tan3x\sim3x,\ \sin5x\sim5x$", r"$=\lim\dfrac{3x}{5x}$"], a=r"$\dfrac35$", chk=lambda: limit(tan(3*x)/sin(5*x), x, 0) == Rational(3,5)),
      dict(q=r"$\lim\limits_{x\to0}\dfrac{\ln(1+4x)}{e^{2x}-1}$", s=[r"$\ln(1+4x)\sim4x,\ e^{2x}-1\sim2x$", r"$=\dfrac{4x}{2x}$"], a=r"$2$", chk=lambda: limit(log(1+4*x)/(exp(2*x)-1), x, 0) == 2),
      dict(q=r"$\lim\limits_{x\to0}\dfrac{1-\cos2x}{x^2}$", s=[r"$1-\cos2x\sim\dfrac{(2x)^2}{2}=2x^2$", r"$=\dfrac{2x^2}{x^2}$"], a=r"$2$", chk=lambda: limit((1-cos(2*x))/x**2, x, 0) == 2)])

T(id='2.4', ch=2, pg=49, les=[], sc='cont', col='#1aa58b',
  t=("Uzluksizlik va uzilish nuqtalari", "Непрерывность и точки разрыва", "Continuity and discontinuities"),
  sub=("Qalamni ko'tarmasdan chizish", "Нарисовать, не отрывая карандаш", "Drawing without lifting the pencil"),
  why=("Uzluksiz funksiya — qalamni qog'ozdan ko'tarmasdan chiziladigan grafik. Uzilishlar real hayotda sakrashlar: narxning keskin o'zgarishi, signalning yoqilishi va o'chishi, raqamli 0/1 holatlari. Kiberxavfsizlikda: trafik grafigidagi keskin sakrash — hujum (DDoS) yoki nosozlik belgisi bo'lishi mumkin.",
       "Непрерывная функция — график, который рисуют, не отрывая карандаша. Разрывы в жизни — это скачки: резкое изменение цены, включение и выключение сигнала, цифровые состояния 0/1. В кибербезопасности: резкий скачок на графике трафика может быть признаком атаки (DDoS) или сбоя.",
       "A continuous function is one you can draw without lifting the pencil. Discontinuities are jumps in real life: a sudden price change, a signal switching on and off, digital 0/1 states. In cybersecurity: a sudden jump in a traffic graph can signal an attack (DDoS) or a failure."),
  th=[(r"$f$ nuqta $a$ da uzluksiz: $\lim\limits_{x\to a}f(x)=f(a)$.", r"$f$ непрерывна в точке $a$: $\lim\limits_{x\to a}f(x)=f(a)$.", r"$f$ is continuous at $a$: $\lim\limits_{x\to a}f(x)=f(a)$."),
      (r"Bartaraf qilinadigan uzilish: chap va o'ng limitlar teng, lekin $f(a)$ ga teng emas yoki $f(a)$ yo'q.", r"Устранимый разрыв: левый и правый пределы равны, но не равны $f(a)$ или $f(a)$ не определено.", r"Removable: the left and right limits are equal but differ from $f(a)$, or $f(a)$ is undefined."),
      (r"I tur (sakrash): $f(a-0)$ va $f(a+0)$ chekli, lekin har xil.", r"I рода (скачок): $f(a-0)$ и $f(a+0)$ конечны, но различны.", r"First kind (jump): $f(a-0)$ and $f(a+0)$ are finite but different."),
      (r"II tur: bir tomonlama limitlardan biri cheksiz yoki mavjud emas.", r"II рода: один из односторонних пределов бесконечен или не существует.", r"Second kind: one of the one-sided limits is infinite or does not exist.")],
  ex=[dict(q=r"$f(x)=\dfrac{x^2-1}{x-1},\ x=1$", s=[r"$f(1)$ —", r"$\lim\limits_{x\to1}\dfrac{(x-1)(x+1)}{x-1}=2$"], a=(r"bartaraf qilinadigan uzilish ($f(1)=2$ deb olsak, uzluksiz)", r"устранимый разрыв (если положить $f(1)=2$, будет непрерывна)", r"removable discontinuity (setting $f(1)=2$ makes it continuous)"), chk=lambda: limit((x**2-1)/(x-1), x, 1) == 2),
      dict(q=r"$f(x)=\dfrac{|x|}{x},\ x=0$", s=[r"$f(0-0)=-1$", r"$f(0+0)=1$"], a=(r"I tur uzilish (sakrash 2 ga teng)", r"разрыв I рода (скачок равен 2)", r"jump discontinuity (jump of 2)"), chk=lambda: limit(Abs(x)/x, x, 0, '-') == -1 and limit(Abs(x)/x, x, 0, '+') == 1),
      dict(q=r"$f(x)=\dfrac{1}{x-3},\ x=3$", s=[r"$f(3-0)=-\infty$", r"$f(3+0)=+\infty$"], a=(r"II tur uzilish", r"разрыв II рода", r"discontinuity of the second kind"), chk=lambda: limit(1/(x-3), x, 3, '+') == oo and limit(1/(x-3), x, 3, '-') == -oo)])

T(id='2.5', ch=2, pg=57, les=[], sc='deriv', col='#1aa58b',
  t=("Hosila", "Производная", "The derivative"),
  sub=("O'zgarish tezligi va urinma", "Скорость изменения и касательная", "Rate of change and the tangent"),
  why=("Hosila — biror kattalik qanchalik tez o'zgarayotgani: tezlik, o'sish sur'ati, narx o'zgarishi. Sun'iy intellekt modellari hosila (gradient) yordamida o'qitiladi. Kiberxavfsizlikda: tarmoq trafigining o'sish tezligini kuzatib, hujumni erta aniqlash mumkin.",
       "Производная — насколько быстро меняется величина: скорость, темп роста, изменение цены. Модели искусственного интеллекта обучаются с помощью производной (градиента). В кибербезопасности: по скорости роста трафика можно рано заметить атаку.",
       "The derivative is how fast a quantity changes: speed, growth rate, price change. AI models are trained using derivatives (gradients). In cybersecurity: watching how fast traffic grows helps detect an attack early."),
  th=[(r"$f'(x_0)=\lim\limits_{\Delta x\to0}\dfrac{f(x_0+\Delta x)-f(x_0)}{\Delta x}$.", r"$f'(x_0)=\lim\limits_{\Delta x\to0}\dfrac{f(x_0+\Delta x)-f(x_0)}{\Delta x}$.", r"$f'(x_0)=\lim\limits_{\Delta x\to0}\dfrac{f(x_0+\Delta x)-f(x_0)}{\Delta x}$."),
      (r"Geometrik ma'no: urinma burchak koeffitsienti; mexanik ma'no: tezlik $v=s'(t)$.", r"Геометрический смысл: угловой коэффициент касательной; механический: скорость $v=s'(t)$.", r"Geometric meaning: slope of the tangent; mechanical meaning: speed $v=s'(t)$."),
      (r"Qoidalar: $(uv)'=u'v+uv'$, $\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}$, $(f(g(x)))'=f'(g)\,g'(x)$.", r"Правила: $(uv)'=u'v+uv'$, $\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}$, $(f(g(x)))'=f'(g)\,g'(x)$.", r"Rules: $(uv)'=u'v+uv'$, $\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}$, $(f(g(x)))'=f'(g)\,g'(x)$."),
      (r"Jadval: $(x^n)'=nx^{n-1}$, $(\sin x)'=\cos x$, $(e^x)'=e^x$, $(\ln x)'=\dfrac1x$. Yuqori tartibli: $y''=(y')'$.", r"Таблица: $(x^n)'=nx^{n-1}$, $(\sin x)'=\cos x$, $(e^x)'=e^x$, $(\ln x)'=\dfrac1x$. Высшие порядки: $y''=(y')'$.", r"Table: $(x^n)'=nx^{n-1}$, $(\sin x)'=\cos x$, $(e^x)'=e^x$, $(\ln x)'=\dfrac1x$. Higher order: $y''=(y')'$.")],
  ex=[dict(q=r"$y=x^3\sin x,\ y'=?$", s=[r"$(uv)'=u'v+uv'$", r"$=3x^2\sin x+x^3\cos x$"], a=r"$y'=3x^2\sin x+x^3\cos x$", chk=lambda: simplify(diff(x**3*sin(x), x) - (3*x**2*sin(x)+x**3*cos(x))) == 0),
      dict(q=r"$y=\dfrac{e^{2x}}{x},\ y'=?$", s=[r"$\left(\frac uv\right)'=\dfrac{u'v-uv'}{v^2}$", r"$=\dfrac{2e^{2x}\cdot x-e^{2x}\cdot1}{x^2}$"], a=r"$y'=\dfrac{e^{2x}(2x-1)}{x^2}$", chk=lambda: simplify(diff(exp(2*x)/x, x) - exp(2*x)*(2*x-1)/x**2) == 0),
      dict(q=r"$y=\ln(x^2+1),\ y''=?$", s=[r"$y'=\dfrac{2x}{x^2+1}$", r"$y''=\dfrac{2(x^2+1)-2x\cdot2x}{(x^2+1)^2}$"], a=r"$y''=\dfrac{2(1-x^2)}{(x^2+1)^2}$", chk=lambda: simplify(diff(log(x**2+1), x, 2) - 2*(1-x**2)/(x**2+1)**2) == 0)])

T(id='2.6', ch=2, pg=80, les=[], sc='lagrange', col='#1aa58b',
  t=("Differensial. Roll, Lagranj, Koshi teoremalari", "Дифференциал. Теоремы Ролля, Лагранжа, Коши", "The differential. Rolle, Lagrange, Cauchy"),
  sub=("Taqribiy hisob va o'rta tezlik", "Приближённый расчёт и средняя скорость", "Approximation and average speed"),
  why=("Differensial yordamida murakkab qiymatlarni tez taqribiy hisoblaymiz va o'lchash xatosini baholaymiz. Lagranj teoremasi: o'rtacha tezlik 60 km/soat bo'lsa, qaysidir paytda spidometr aynan 60 ni ko'rsatgan — yo'ldagi o'rtacha tezlik kameralari shunga asoslanadi. Kiberxavfsizlikda: sensor va o'lchov xatolarini baholashda kerak.",
       "С помощью дифференциала быстро считают приближённые значения и оценивают погрешность измерений. Теорема Лагранжа: если средняя скорость 60 км/ч, то в какой-то момент спидометр показывал ровно 60 — на этом основаны камеры средней скорости. В кибербезопасности: оценка погрешностей датчиков и измерений.",
       "The differential gives quick approximations and estimates of measurement error. Lagrange's theorem: if your average speed was 60 km/h, at some moment the speedometer showed exactly 60; average-speed cameras rely on this. In cybersecurity: estimating sensor and measurement errors."),
  th=[(r"Differensial: $dy=f'(x)\,dx$, va $\Delta y\approx dy$ kichik $\Delta x$ da.", r"Дифференциал: $dy=f'(x)\,dx$, и $\Delta y\approx dy$ при малых $\Delta x$.", r"Differential: $dy=f'(x)\,dx$, and $\Delta y\approx dy$ for small $\Delta x$."),
      (r"Roll: $f(a)=f(b)$ bo'lsa, $\exists c\in(a,b)$: $f'(c)=0$.", r"Ролль: если $f(a)=f(b)$, то $\exists c\in(a,b)$: $f'(c)=0$.", r"Rolle: if $f(a)=f(b)$ then $\exists c\in(a,b)$ with $f'(c)=0$."),
      (r"Lagranj: $f(b)-f(a)=f'(c)(b-a)$ — urinma vatarga parallel.", r"Лагранж: $f(b)-f(a)=f'(c)(b-a)$ — касательная параллельна хорде.", r"Lagrange: $f(b)-f(a)=f'(c)(b-a)$: the tangent is parallel to the chord."),
      (r"Koshi: $\dfrac{f(b)-f(a)}{g(b)-g(a)}=\dfrac{f'(c)}{g'(c)}$.", r"Коши: $\dfrac{f(b)-f(a)}{g(b)-g(a)}=\dfrac{f'(c)}{g'(c)}$.", r"Cauchy: $\dfrac{f(b)-f(a)}{g(b)-g(a)}=\dfrac{f'(c)}{g'(c)}$.")],
  ex=[dict(q=r"$\sqrt{4{,}02}\approx\ ?$", s=[r"$f=\sqrt x,\ x=4,\ dx=0{,}02$", r"$dy=\dfrac{1}{2\sqrt x}dx=\dfrac{0{,}02}{4}=0{,}005$", r"$\sqrt{4{,}02}\approx2+0{,}005$"], a=r"$\approx2{,}005$", chk=lambda: abs(float(sqrt(Rational(402,100))) - 2.005) < 1e-4),
      dict(q=(r"$f=x^2,\ [1;3]$ — Lagranj teoremasidagi $c$", r"$f=x^2,\ [1;3]$ — точка $c$ из теоремы Лагранжа", r"$f=x^2,\ [1;3]$: the point $c$ in Lagrange's theorem"), s=[r"$\dfrac{f(3)-f(1)}{3-1}=\dfrac{9-1}{2}=4$", r"$f'(c)=2c=4$"], a=r"$c=2$", chk=lambda: solve(Eq(2*x, Rational(9-1,2)), x) == [2]),
      dict(q=(r"$f=x^2-4x+3,\ [1;3]$ — Roll teoremasidagi $c$", r"$f=x^2-4x+3,\ [1;3]$ — точка $c$ из теоремы Ролля", r"$f=x^2-4x+3,\ [1;3]$: the point $c$ in Rolle's theorem"), s=[r"$f(1)=0=f(3)$", r"$f'(c)=2c-4=0$"], a=r"$c=2$", chk=lambda: (x**2-4*x+3).subs(x,1) == 0 == (x**2-4*x+3).subs(x,3) and solve(2*x-4, x) == [2])])

T(id='2.7', ch=2, pg=90, les=[], sc='lhopital', col='#1aa58b',
  t=("Lopital qoidasi", "Правило Лопиталя", "L'Hôpital's rule"),
  sub=("0/0 va ∞/∞ ni ochish", "Раскрытие 0/0 и ∞/∞", "Resolving 0/0 and ∞/∞"),
  why=("Lopital qoidasi ikki kattalikdan qaysi biri tezroq o'sishini aniqlaydi: $\\ln x$, $x^2$ yoki $e^x$. Bu algoritmlarni taqqoslashda muhim. Kiberxavfsizlikda: kalit uzunligi oshganda bruteforce vaqti eksponensial ($2^n$), shifrlash vaqti esa polinomial o'sadi — shuning uchun uzun kalit xavfsiz.",
       "Правило Лопиталя показывает, какая из величин растёт быстрее: $\\ln x$, $x^2$ или $e^x$. Это важно при сравнении алгоритмов. В кибербезопасности: при увеличении длины ключа время перебора растёт экспоненциально ($2^n$), а время шифрования — полиномиально, поэтому длинный ключ безопасен.",
       "L'Hôpital's rule tells which of two quantities grows faster: $\\ln x$, $x^2$ or $e^x$. That matters when comparing algorithms. In cybersecurity: as the key gets longer, brute-force time grows exponentially ($2^n$) while encryption time grows polynomially, which is why long keys are safe."),
  th=[(r"$\dfrac00$ yoki $\dfrac\infty\infty$ bo'lsa: $\lim\dfrac{f(x)}{g(x)}=\lim\dfrac{f'(x)}{g'(x)}$ (o'ng tomon mavjud bo'lsa).", r"При $\dfrac00$ или $\dfrac\infty\infty$: $\lim\dfrac{f(x)}{g(x)}=\lim\dfrac{f'(x)}{g'(x)}$ (если правый предел существует).", r"For $\dfrac00$ or $\dfrac\infty\infty$: $\lim\dfrac{f(x)}{g(x)}=\lim\dfrac{f'(x)}{g'(x)}$ (if the right side exists)."),
      (r"Qoidani bir necha marta qo'llash mumkin.", r"Правило можно применять несколько раз.", r"The rule can be applied several times."),
      (r"$0\cdot\infty$ va $\infty-\infty$ ni kasrga keltiramiz; $1^\infty$, $0^0$, $\infty^0$ — logarifmlab.", r"$0\cdot\infty$ и $\infty-\infty$ приводят к дроби; $1^\infty$, $0^0$, $\infty^0$ — логарифмированием.", r"Turn $0\cdot\infty$ and $\infty-\infty$ into a fraction; handle $1^\infty$, $0^0$, $\infty^0$ by taking logarithms."),
      (r"O'sish tartibi: $\ln x\ll x^k\ll a^x$ ($x\to\infty$).", r"Порядок роста: $\ln x\ll x^k\ll a^x$ ($x\to\infty$).", r"Growth order: $\ln x\ll x^k\ll a^x$ ($x\to\infty$).")],
  ex=[dict(q=r"$\lim\limits_{x\to0}\dfrac{e^x-1-x}{x^2}$", s=[r"$\frac00\Rightarrow\lim\dfrac{e^x-1}{2x}$", r"$\frac00\Rightarrow\lim\dfrac{e^x}{2}$"], a=r"$\dfrac12$", chk=lambda: limit((exp(x)-1-x)/x**2, x, 0) == Rational(1,2)),
      dict(q=r"$\lim\limits_{x\to\infty}\dfrac{\ln x}{x}$", s=[r"$\frac\infty\infty\Rightarrow\lim\dfrac{1/x}{1}$"], a=r"$0$", chk=lambda: limit(log(x)/x, x, oo) == 0),
      dict(q=r"$\lim\limits_{x\to\infty}\dfrac{x^2}{e^x}$", s=[r"$\Rightarrow\lim\dfrac{2x}{e^x}$", r"$\Rightarrow\lim\dfrac{2}{e^x}$"], a=r"$0$", chk=lambda: limit(x**2/exp(x), x, oo) == 0)])

T(id='2.8', ch=2, pg=94, les=[], sc='study', col='#1aa58b',
  t=("Funksiyani hosila yordamida tekshirish", "Исследование функции с помощью производной", "Studying a function with derivatives"),
  sub=("O'sish, ekstremum, qavariqlik", "Рост, экстремум, выпуклость", "Growth, extrema, concavity"),
  why=("Eng katta foyda, eng kichik xarajat, eng qisqa vaqt — barchasi ekstremum masalasi. $f'$ funksiya qayerda o'sishini, $f''$ esa egilishini ko'rsatadi. Kiberxavfsizlikda: xavfsizlik va tezlik o'rtasidagi eng yaxshi muvozanatni (masalan, xeshlash iteratsiyalari soni) tanlash.",
       "Наибольшая прибыль, наименьшие затраты, кратчайшее время — всё это задачи на экстремум. $f'$ показывает, где функция растёт, а $f''$ — её изгиб. В кибербезопасности: выбор лучшего баланса между безопасностью и скоростью (например, число итераций хеширования).",
       "The biggest profit, the lowest cost, the shortest time: all extremum problems. $f'$ shows where a function grows and $f''$ shows how it bends. In cybersecurity: choosing the best balance between security and speed (for example, the number of hashing iterations)."),
  th=[(r"$f'>0$ — o'sadi, $f'<0$ — kamayadi.", r"$f'>0$ — возрастает, $f'<0$ — убывает.", r"$f'>0$: increasing; $f'<0$: decreasing."),
      (r"Ekstremum: $f'(x_0)=0$ va $f'$ ishorasini o'zgartiradi ($+\to-$ max, $-\to+$ min); yoki $f''(x_0)<0$ max, $f''(x_0)>0$ min.", r"Экстремум: $f'(x_0)=0$ и $f'$ меняет знак ($+\to-$ max, $-\to+$ min); или $f''(x_0)<0$ max, $f''(x_0)>0$ min.", r"Extremum: $f'(x_0)=0$ and $f'$ changes sign ($+\to-$ max, $-\to+$ min); or $f''(x_0)<0$ max, $f''(x_0)>0$ min."),
      (r"$f''>0$ — botiq (pastga qavariq), $f''<0$ — qavariq; $f''$ ishora almashgan joy — egilish nuqtasi.", r"$f''>0$ — выпукла вниз, $f''<0$ — выпукла вверх; где $f''$ меняет знак — точка перегиба.", r"$f''>0$: concave up; $f''<0$: concave down; where $f''$ changes sign: inflection point."),
      (r"Asimptotalar: vertikal $x=a$ ($f\to\infty$), og'ma $y=kx+b$: $k=\lim\frac{f}{x}$, $b=\lim(f-kx)$.", r"Асимптоты: вертикальная $x=a$ ($f\to\infty$), наклонная $y=kx+b$: $k=\lim\frac{f}{x}$, $b=\lim(f-kx)$.", r"Asymptotes: vertical $x=a$ ($f\to\infty$); slant $y=kx+b$ with $k=\lim\frac{f}{x}$, $b=\lim(f-kx)$.")],
  ex=[dict(q=(r"$f=x^3-3x$: ekstremumlar", r"$f=x^3-3x$: экстремумы", r"$f=x^3-3x$: extrema"), s=[r"$f'=3x^2-3=0\Rightarrow x=\pm1$", r"$f''=6x$: $f''(-1)=-6<0,\ f''(1)=6>0$"], a=r"$\max f(-1)=2,\ \min f(1)=-2$", chk=lambda: set(solve(3*x**2-3, x)) == {-1, 1} and (x**3-3*x).subs(x,-1) == 2 and (x**3-3*x).subs(x,1) == -2),
      dict(q=(r"$f=x^3-3x$ ning $[0;2]$ dagi eng katta va eng kichik qiymati", r"Наибольшее и наименьшее значение $f=x^3-3x$ на $[0;2]$", r"Largest and smallest value of $f=x^3-3x$ on $[0;2]$"), s=[r"$x=1\in[0;2]$: $f(1)=-2$", r"$f(0)=0,\ f(2)=8-6=2$"], a=r"$\max=2\ (x=2),\ \min=-2\ (x=1)$", chk=lambda: [(x**3-3*x).subs(x,v) for v in (0,1,2)] == [0,-2,2]),
      dict(q=(r"$f=\dfrac{x^2}{x-1}$: asimptotalar", r"$f=\dfrac{x^2}{x-1}$: асимптоты", r"$f=\dfrac{x^2}{x-1}$: asymptotes"), s=[r"$x\to1:\ f\to\infty\Rightarrow x=1$", r"$k=\lim\dfrac{x}{x-1}=1,\ b=\lim\left(\dfrac{x^2}{x-1}-x\right)=\lim\dfrac{x}{x-1}=1$"], a=r"$x=1,\ \ y=x+1$", chk=lambda: limit(x**2/(x-1)/x, x, oo) == 1 and limit(x**2/(x-1)-x, x, oo) == 1)])

T(id='2.9', ch=2, pg=118, les=[], sc='interp', col='#1aa58b',
  t=("Lagranj interpolyatsion formulasi", "Интерполяционная формула Лагранжа", "Lagrange interpolation"),
  sub=("Nuqtalardan egri chiziq", "Кривая через точки", "A curve through points"),
  why=("Bir nechta o'lchangan nuqtadan butun egri chiziqni tiklash: yetishmayotgan ma'lumotni to'ldirish, grafika, animatsiya. Kiberxavfsizlikda bevosita ishlatiladi: Shamir sirni bo'lish sxemasida maxfiy kalit polinomning $L(0)$ qiymati bo'lib, uni faqat yetarlicha ishtirokchi nuqtalarini birlashtirib Lagranj formulasi bilan tiklaydi.",
       "Восстановить всю кривую по нескольким измеренным точкам: заполнение пропусков в данных, графика, анимация. В кибербезопасности используется напрямую: в схеме разделения секрета Шамира секретный ключ — это значение многочлена $L(0)$, и его восстанавливают по формуле Лагранжа, только объединив точки достаточного числа участников.",
       "Rebuild a whole curve from a few measured points: filling gaps in data, graphics, animation. In cybersecurity it is used directly: in Shamir's secret sharing the secret key is the value $L(0)$ of a polynomial, and only enough participants together can rebuild it with Lagrange's formula."),
  th=[(r"$n+1$ ta nuqtadan darajasi $\le n$ bo'lgan yagona ko'phad o'tadi.", r"Через $n+1$ точку проходит единственный многочлен степени $\le n$.", r"Exactly one polynomial of degree $\le n$ passes through $n+1$ points."),
      (r"$L(x)=\sum\limits_{i=0}^{n}y_i\prod\limits_{j\ne i}\dfrac{x-x_j}{x_i-x_j}$.", r"$L(x)=\sum\limits_{i=0}^{n}y_i\prod\limits_{j\ne i}\dfrac{x-x_j}{x_i-x_j}$.", r"$L(x)=\sum\limits_{i=0}^{n}y_i\prod\limits_{j\ne i}\dfrac{x-x_j}{x_i-x_j}$."),
      (r"Chiziqli (2 nuqta): $L(x)=y_0\dfrac{x-x_1}{x_0-x_1}+y_1\dfrac{x-x_0}{x_1-x_0}$.", r"Линейная (2 точки): $L(x)=y_0\dfrac{x-x_1}{x_0-x_1}+y_1\dfrac{x-x_0}{x_1-x_0}$.", r"Linear (2 points): $L(x)=y_0\dfrac{x-x_1}{x_0-x_1}+y_1\dfrac{x-x_0}{x_1-x_0}$."),
      (r"Har bir bazis ko'phad o'z nuqtasida 1, qolganlarida 0 ga teng.", r"Каждый базисный многочлен равен 1 в своей точке и 0 в остальных.", r"Each basis polynomial equals 1 at its own point and 0 at the others.")],
  ex=[dict(q=r"$(0;1),\ (1;3),\ (2;7)$", s=[r"$L=1\cdot\frac{(x-1)(x-2)}{2}+3\cdot\frac{x(x-2)}{-1}+7\cdot\frac{x(x-1)}{2}$", r"$=\frac{x^2-3x+2}{2}-3x^2+6x+\frac{7x^2-7x}{2}$"], a=r"$L(x)=x^2+x+1$", chk=lambda: expand(interpolate([(0,1),(1,3),(2,7)], x)) == x**2+x+1),
      dict(q=r"$(1;2),\ (3;8):\ L(2)=?$", s=[r"$L=2\cdot\frac{x-3}{-2}+8\cdot\frac{x-1}{2}=3x-1$"], a=r"$L(2)=5$", chk=lambda: interpolate([(1,2),(3,8)], x).subs(x,2) == 5),
      dict(q=(r"Shamir: ulushlar $(1;5),(2;8),(3;13)$. Sir $L(0)=?$", r"Шамир: доли $(1;5),(2;8),(3;13)$. Секрет $L(0)=?$", r"Shamir: shares $(1;5),(2;8),(3;13)$. Secret $L(0)=?$"), s=[r"$L(0)=5\frac{(0-2)(0-3)}{(1-2)(1-3)}+8\frac{(0-1)(0-3)}{(2-1)(2-3)}+13\frac{(0-1)(0-2)}{(3-1)(3-2)}$", r"$=15-24+13$"], a=r"$4$", chk=lambda: interpolate([(1,5),(2,8),(3,13)], x).subs(x,0) == 4)])
