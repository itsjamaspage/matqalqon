from more1 import *

M('2.6', ("$dx$, $dy$ belgilarini Leybnits kiritgan. Roll 1691 yilda ko'phadlar uchun teoremasini isbotladi, Lagranj 1797 yilda o'rta qiymat teoremasini yozdi, Koshi esa 1823 yilda uni umumlashtirdi. Bu teoremalar hosiladan funksiya haqida xulosa chiqarishga, masalan xatoni baholashga imkon berdi.",
           "Обозначения $dx$, $dy$ ввёл Лейбниц. Ролль в 1691 году доказал свою теорему для многочленов, Лагранж в 1797 году записал теорему о среднем значении, а Коши в 1823 году обобщил её. Эти теоремы позволили делать выводы о функции по её производной, например оценивать погрешность.",
           "Leibniz introduced the symbols $dx$ and $dy$. Rolle proved his theorem for polynomials in 1691, Lagrange stated the mean value theorem in 1797, and Cauchy generalised it in 1823. These theorems let you draw conclusions about a function from its derivative, for example to bound an error."),
  [("Kalkulyatorsiz taqribiy hisob: $\\sqrt{4{,}02}$, $1{,}01^{10}$", "Приближённый расчёт без калькулятора: $\\sqrt{4{,}02}$, $1{,}01^{10}$", "Approximation without a calculator: $\\sqrt{4.02}$, $1.01^{10}$"),
   ("O'lchash va asboblar xatosini baholash", "Оценка погрешности измерений и приборов", "Estimating measurement and instrument error"),
   ("Yo'ldagi o'rtacha tezlik kameralari", "Камеры средней скорости на дорогах", "Average-speed cameras on roads"),
   ("Sonli usullarda xatoliklar chegarasi", "Оценки ошибок в численных методах", "Error bounds in numerical methods")],
  [dict(q=r"$(2{,}01)^3\approx\ ?$", s=[r"$f=x^3,\ x=2,\ dx=0{,}01$", r"$dy=3x^2dx=12\cdot0{,}01=0{,}12$"], a=r"$\approx8{,}12\ \ (2{,}01^3=8{,}120601)$", chk=lambda: Rational(201,100)**3 == Rational(8120601,1000000)),
   dict(q=(r"$f=\sqrt x,\ [1;4]$ — Lagranj teoremasidagi $c$", r"$f=\sqrt x,\ [1;4]$ — точка $c$ из теоремы Лагранжа", r"$f=\sqrt x,\ [1;4]$: the point $c$ in Lagrange's theorem"), s=[r"$\dfrac{f(4)-f(1)}{4-1}=\dfrac{2-1}{3}=\dfrac13$", r"$f'(c)=\dfrac{1}{2\sqrt c}=\dfrac13\Rightarrow\sqrt c=\dfrac32$"], a=r"$c=\dfrac94$", chk=lambda: solve(Eq(1/(2*sqrt(x)), Rational(1,3)), x) == [Rational(9,4)])])

M('2.7', ("Qoida 1696 yilda Gilyom de Lopitalning birinchi matematik analiz darsligida chop etilgan, lekin uni aslida uning ustozi Iogann Bernulli topgan — Lopital unga dars uchun pul to'lab, kashfiyotlarini nashr qilish huquqini olgan edi. Maqsad: $\\frac00$ kabi «aniqmas» ifodalar limitini oson topish.",
           "Правило опубликовано в 1696 году в первом учебнике анализа Гийома де Лопиталя, но на самом деле его открыл его учитель Иоганн Бернулли — Лопиталь платил ему за уроки и получил право публиковать его открытия. Цель: легко находить пределы неопределённостей вида $\\frac00$.",
           "The rule was published in 1696 in Guillaume de l'Hôpital's first calculus textbook, but it was actually found by his teacher Johann Bernoulli: l'Hôpital paid him for lessons and the right to publish his discoveries. The goal: an easy way to find limits of indeterminate forms like $\\frac00$."),
  [("Algoritmlarni taqqoslash: qaysi biri tezroq o'sadi", "Сравнение алгоритмов: что растёт быстрее", "Comparing algorithms: which grows faster"),
   ("Fizika va muhandislikda chegaraviy holatlar", "Предельные случаи в физике и технике", "Limiting cases in physics and engineering"),
   ("Ehtimollar va statistikada taqsimotlarning «dumlari»", "«Хвосты» распределений в вероятности и статистике", "The tails of distributions in probability and statistics"),
   ("Kriptografiya: bruteforce $2^n$ va polinomial vaqt", "Криптография: перебор $2^n$ против полиномиального времени", "Cryptography: $2^n$ brute force versus polynomial time")],
  [dict(q=r"$\lim\limits_{x\to0}\dfrac{x-\sin x}{x^3}$", s=[r"$\frac00\Rightarrow\lim\dfrac{1-\cos x}{3x^2}$", r"$\frac00\Rightarrow\lim\dfrac{\sin x}{6x}=\dfrac16$"], a=r"$\dfrac16$", chk=lambda: limit((x-sin(x))/x**3, x, 0) == Rational(1,6)),
   dict(q=r"$\lim\limits_{x\to0^+}x\ln x$", s=[r"$0\cdot\infty=\lim\dfrac{\ln x}{1/x}$", r"$\frac\infty\infty\Rightarrow\lim\dfrac{1/x}{-1/x^2}=\lim(-x)$"], a=r"$0$", chk=lambda: limit(x*log(x), x, 0, '+') == 0)])

M('2.8', ("Eng katta va eng kichik qiymatni topish usulini Ferma 1630-yillarda, hosila rasmiy paydo bo'lishidan oldin topgan. Nyuton va Leybnits hosila bilan buni umumiy usulga aylantirishdi. Sabab: optika, mexanika va astronomiyada eng qisqa yo'l, eng katta masofa kabi masalalar.",
           "Способ находить наибольшее и наименьшее значения Ферма нашёл в 1630-х годах, ещё до появления производной. Ньютон и Лейбниц с помощью производной превратили его в общий метод. Причина — задачи оптики, механики и астрономии: кратчайший путь, наибольшее расстояние и т. п.",
           "Fermat found a way to locate maxima and minima in the 1630s, before the derivative formally existed. Newton and Leibniz turned it into a general method with the derivative. The reason: problems in optics, mechanics and astronomy, such as the shortest path or greatest distance."),
  [("Biznes: eng katta foyda, eng kam xarajat", "Бизнес: наибольшая прибыль, наименьшие затраты", "Business: maximum profit, minimum cost"),
   ("Muhandislik: eng kam material bilan eng mustahkam konstruksiya", "Инженерия: наиболее прочная конструкция из наименьшего материала", "Engineering: the strongest structure from the least material"),
   ("Grafiklarni tahlil qilish: o'sish, cho'qqi, burilish", "Анализ графиков: рост, пики, перегибы", "Reading graphs: growth, peaks, turning points"),
   ("Xavfsizlik va tezlik o'rtasidagi eng yaxshi muvozanat", "Лучший баланс между безопасностью и скоростью", "The best balance between security and speed")],
  [dict(q=(r"$f=xe^{-x}$: ekstremum", r"$f=xe^{-x}$: экстремум", r"$f=xe^{-x}$: extremum"), s=[r"$f'=e^{-x}-xe^{-x}=e^{-x}(1-x)=0\Rightarrow x=1$", r"$f'$: $+\to-$"], a=r"$\max f(1)=\dfrac1e$", chk=lambda: solve(diff(x*exp(-x), x), x) == [1] and (x*exp(-x)).subs(x,1) == exp(-1)),
   dict(q=(r"$f=x^4-2x^2$: egilish nuqtalari", r"$f=x^4-2x^2$: точки перегиба", r"$f=x^4-2x^2$: inflection points"), s=[r"$f'=4x^3-4x,\ f''=12x^2-4$", r"$12x^2-4=0\Rightarrow x^2=\dfrac13$"], a=r"$x=\pm\dfrac{1}{\sqrt3}$", chk=lambda: set(solve(diff(x**4-2*x**2, x, 2), x)) == {1/sqrt(3), -1/sqrt(3)})])

M('2.9', ("Formulani Lagranj 1795 yilda nashr qilgan (undan oldin Uoring 1779 va Eyler topgan). Astronomlar jadvallardagi o'lchovlar orasidagi qiymatlarni topishi kerak edi. 1979 yilda Adi Shamir shu formulaga asoslanib sirni bir necha kishi orasida bo'lish sxemasini yaratdi.",
           "Формулу опубликовал Лагранж в 1795 году (до него её нашли Уоринг в 1779 году и Эйлер). Астрономам нужно было находить значения между измерениями в таблицах. В 1979 году Ади Шамир на основе этой формулы создал схему разделения секрета между несколькими людьми.",
           "Lagrange published the formula in 1795 (Waring in 1779 and Euler had found it earlier). Astronomers needed values between the measurements in their tables. In 1979 Adi Shamir built a scheme for splitting a secret among several people on this formula."),
  [("Shamir sirni bo'lish sxemasi (kalitlarni xavfsiz saqlash)", "Схема разделения секрета Шамира (безопасное хранение ключей)", "Shamir's secret sharing (storing keys safely)"),
   ("Yetishmayotgan ma'lumotni to'ldirish (sensorlar, ob-havo)", "Заполнение пропусков в данных (датчики, погода)", "Filling gaps in data (sensors, weather)"),
   ("Kompyuter grafikasi va animatsiyada silliq egri chiziqlar", "Гладкие кривые в графике и анимации", "Smooth curves in graphics and animation"),
   ("Xatolarni tuzatuvchi kodlar (Rid–Solomon: QR-kod, disklar)", "Коды с исправлением ошибок (Рида–Соломона: QR-коды, диски)", "Error-correcting codes (Reed–Solomon: QR codes, discs)")],
  [dict(q=r"$(-1;2),\ (0;1),\ (1;2)$", s=[r"$L=2\cdot\frac{x(x-1)}{2}+1\cdot\frac{(x+1)(x-1)}{-1}+2\cdot\frac{(x+1)x}{2}$", r"$=x^2-x-x^2+1+x^2+x$"], a=r"$L(x)=x^2+1$", chk=lambda: expand(interpolate([(-1,2),(0,1),(1,2)], x)) == x**2+1),
   dict(q=(r"Shamir (2 ulush): $(1;7),\ (2;10)$. Sir?", r"Шамир (2 доли): $(1;7),\ (2;10)$. Секрет?", r"Shamir (2 shares): $(1;7),\ (2;10)$. Secret?"), s=[r"$L(x)=7\frac{x-2}{-1}+10\frac{x-1}{1}=3x+4$", r"$L(0)=4$"], a=r"$4$", chk=lambda: interpolate([(1,7),(2,10)], x).subs(x,0) == 4)])

M('3.1', ("Integralni Nyuton va Leybnits hosilaning teskarisi sifatida yaratishgan. Leybnits 1675 yilda $\\int$ belgisini kiritgan — bu lotincha summa so'zining cho'zilgan S harfi. Maqsad: tezlikdan bosib o'tilgan yo'lni, o'zgarish sur'atidan umumiy miqdorni tiklash.",
           "Интеграл Ньютон и Лейбниц создали как обратное к производной. Лейбниц в 1675 году ввёл знак $\\int$ — вытянутую букву S от латинского summa. Цель: по скорости восстановить путь, по скорости изменения — общее количество.",
           "Newton and Leibniz created the integral as the reverse of the derivative. Leibniz introduced the sign $\\int$ in 1675, a stretched S for the Latin summa. The goal: recover distance from speed, and a total from its rate of change."),
  [("Fizika: tezlikdan yo'l, kuchdan ish", "Физика: путь по скорости, работа по силе", "Physics: distance from speed, work from force"),
   ("Iqtisod: marjinal xarajatdan umumiy xarajat", "Экономика: общие затраты по предельным", "Economics: total cost from marginal cost"),
   ("Muhandislik: differensial tenglamalarni yechish", "Инженерия: решение дифференциальных уравнений", "Engineering: solving differential equations"),
   ("Tarmoq: trafik tezligidan uzatilgan hajm", "Сети: переданный объём по скорости трафика", "Networks: data volume from traffic speed")],
  [dict(q=r"$\int\cos3x\,dx$", s=[r"$t=3x,\ dx=\frac{dt}{3}$", r"$=\frac13\int\cos t\,dt$"], a=r"$\dfrac{\sin3x}{3}+C$", chk=lambda: simplify(diff(sin(3*x)/3, x) - cos(3*x)) == 0),
   dict(q=r"$\int xe^x\,dx$", s=[r"$u=x,\ dv=e^xdx\Rightarrow du=dx,\ v=e^x$", r"$=xe^x-\int e^xdx$"], a=r"$(x-1)e^x+C$", chk=lambda: simplify(diff((x-1)*exp(x), x) - x*exp(x)) == 0)])

M('3.2', ("Kasrni sodda kasrlarga ajratib integrallash usulini Leybnits va Iogann Bernulli 1702–1703 yillarda ishlab chiqishgan. Ular har qanday ratsional funksiya integrali ko'phad, logarifm va arktangens orqali ifodalanishini ko'rsatishdi.",
           "Метод интегрирования через разложение на простейшие дроби разработали Лейбниц и Иоганн Бернулли в 1702–1703 годах. Они показали, что интеграл любой рациональной функции выражается через многочлены, логарифмы и арктангенсы.",
           "Leibniz and Johann Bernoulli developed integration by partial fractions in 1702–1703. They showed that the integral of any rational function can be written with polynomials, logarithms and arctangents."),
  [("Boshqaruv tizimlari: Laplas almashtirishi", "Системы управления: преобразование Лапласа", "Control systems: the Laplace transform"),
   ("Elektr zanjirlari: kondensator va g'altak", "Электрические цепи: конденсаторы и катушки", "Electric circuits: capacitors and coils"),
   ("Kimyo: reaksiya tezligi tenglamalari", "Химия: уравнения скорости реакций", "Chemistry: reaction-rate equations"),
   ("Navbatlar nazariyasi: server va tarmoq navbatlari", "Теория очередей: очереди серверов и сетей", "Queueing theory: server and network queues")],
  [dict(q=r"$\int\dfrac{dx}{x(x+1)}$", s=[r"$\dfrac{1}{x(x+1)}=\dfrac1x-\dfrac1{x+1}$", r"$=\ln|x|-\ln|x+1|+C$"], a=r"$\ln\left|\dfrac{x}{x+1}\right|+C$", chk=lambda: simplify(diff(log(x/(x+1)), x) - 1/(x*(x+1))) == 0),
   dict(q=r"$\int\dfrac{x\,dx}{\sqrt{x+1}}$", s=[r"$t=\sqrt{x+1},\ x=t^2-1,\ dx=2t\,dt$", r"$=\int\dfrac{(t^2-1)2t}{t}dt=2\int(t^2-1)dt=\frac23t^3-2t$"], a=r"$\dfrac23(x+1)^{3/2}-2\sqrt{x+1}+C$", chk=lambda: simplify(diff(Rational(2,3)*(x+1)**Rational(3,2)-2*sqrt(x+1), x) - x/sqrt(x+1)) == 0)])

M('3.3', ("Trigonometrik integrallarni XVIII asrda Eyler muntazam o'rgangan. Universal almashtirish $t=\\tan\\frac x2$ Eyler davridan ma'lum, keyinchalik Veyershtrass nomi bilan atala boshlagan. Sabab: astronomiya va to'lqinlar nazariyasida sinus va kosinuslardan integral olish kerak edi.",
           "Тригонометрические интегралы систематически изучал Эйлер в XVIII веке. Универсальная подстановка $t=\\tan\\frac x2$ известна со времён Эйлера, позже её стали называть подстановкой Вейерштрасса. Причина: в астрономии и теории волн нужно было интегрировать синусы и косинусы.",
           "Euler studied trigonometric integrals systematically in the 18th century. The universal substitution $t=\\tan\\frac x2$ was known since Euler's time and later named after Weierstrass. The reason: astronomy and wave theory needed integrals of sines and cosines."),
  [("O'zgaruvchan tokning o'rtacha quvvati", "Средняя мощность переменного тока", "Average power of AC current"),
   ("Tovush va radio to'lqinlar energiyasi", "Энергия звуковых и радиоволн", "Energy of sound and radio waves"),
   ("Furye qatorlari koeffitsiyentlarini hisoblash", "Вычисление коэффициентов рядов Фурье", "Computing Fourier series coefficients"),
   ("Yon kanal hujumlari: quvvat signalini tahlil qilish", "Атаки по побочным каналам: анализ сигнала мощности", "Side-channel attacks: analysing power traces")],
  [dict(q=r"$\int\cos^2x\,dx$", s=[r"$=\int\dfrac{1+\cos2x}{2}dx$"], a=r"$\dfrac x2+\dfrac{\sin2x}{4}+C$", chk=lambda: simplify(diff(x/2+sin(2*x)/4, x) - cos(x)**2) == 0),
   dict(q=r"$\int\dfrac{dx}{1+\cos x}$", s=[r"$t=\tan\frac x2:\ 1+\cos x=\dfrac{2}{1+t^2},\ dx=\dfrac{2dt}{1+t^2}$", r"$=\int dt=t$"], a=r"$\tan\dfrac x2+C$", chk=lambda: simplify(diff(tan(x/2), x) - 1/(1+cos(x))) == 0)])

M('3.4', ("Yuzani ingichka bo'laklar yig'indisi bilan topish g'oyasi Arximedga (miloddan avvalgi III asr) borib taqaladi — u parabola segmenti yuzini shunday topgan. Nyuton va Leybnits yuza bilan hosila orasidagi bog'lanishni (Nyuton–Leybnits formulasi) kashf qilishdi. Riman 1854 yilda aniq integralning qat'iy ta'rifini berdi.",
           "Идея находить площадь суммой тонких полосок восходит к Архимеду (III век до н. э.) — так он нашёл площадь параболического сегмента. Ньютон и Лейбниц открыли связь площади с производной (формула Ньютона–Лейбница). Риман в 1854 году дал строгое определение определённого интеграла.",
           "The idea of finding an area as a sum of thin strips goes back to Archimedes (3rd century BC), who found the area of a parabolic segment this way. Newton and Leibniz discovered the link between area and the derivative (the Newton–Leibniz formula). Riemann gave the rigorous definition of the definite integral in 1854."),
  [("Yuza, masofa, sarflangan energiya", "Площадь, путь, затраченная энергия", "Area, distance, energy used"),
   ("Statistika: o'rtacha qiymat va ehtimol", "Статистика: среднее значение и вероятность", "Statistics: averages and probabilities"),
   ("Kompyuterda sonli integrallash (trapetsiya, Simpson)", "Численное интегрирование (трапеции, Симпсон)", "Numerical integration (trapezoid, Simpson)"),
   ("Server orqali bir kunda o'tgan trafik hajmi", "Объём трафика через сервер за сутки", "Daily traffic volume through a server")],
  [dict(q=r"$\int_1^e\dfrac{dx}{x}$", s=[r"$=[\ln x]_1^e=\ln e-\ln1$"], a=r"$1$", chk=lambda: integrate(1/x, (x,1,E)) == 1),
   dict(q=r"$\int_0^1e^{2x}dx$", s=[r"$=\left[\frac12e^{2x}\right]_0^1=\frac12e^2-\frac12$"], a=r"$\dfrac{e^2-1}{2}\approx3{,}19$", chk=lambda: simplify(integrate(exp(2*x), (x,0,1)) - (exp(2)-1)/2) == 0)])

M('3.5', ("Cheksiz oraliqdagi integrallar XVIII asrda paydo bo'ldi: Eyler 1729–1730 yillarda gamma-funksiyani $\\int_0^\\infty$ ko'rinishida yozgan. Koshi xosmas integrallarni limit orqali aniq ta'rifladi. Laplas va Gauss ehtimollar nazariyasida $\\int_{-\\infty}^{\\infty}e^{-x^2}dx=\\sqrt\\pi$ ni ishlatgan.",
           "Интегралы по бесконечному промежутку появились в XVIII веке: Эйлер в 1729–1730 годах записал гамма-функцию в виде $\\int_0^\\infty$. Коши строго определил несобственные интегралы через предел. Лаплас и Гаусс использовали $\\int_{-\\infty}^{\\infty}e^{-x^2}dx=\\sqrt\\pi$ в теории вероятностей.",
           "Integrals over infinite intervals appeared in the 18th century: Euler wrote the gamma function as $\\int_0^\\infty$ in 1729–1730. Cauchy defined improper integrals precisely through limits. Laplace and Gauss used $\\int_{-\\infty}^{\\infty}e^{-x^2}dx=\\sqrt\\pi$ in probability theory."),
  [("Ehtimollar: normal va eksponensial taqsimot", "Вероятность: нормальное и экспоненциальное распределения", "Probability: normal and exponential distributions"),
   ("Fizika: radioaktiv yemirilish, zaryadning to'liq energiyasi", "Физика: радиоактивный распад, полная энергия заряда", "Physics: radioactive decay, total energy of a charge"),
   ("Signal energiyasi va Laplas almashtirishi", "Энергия сигнала и преобразование Лапласа", "Signal energy and the Laplace transform"),
   ("So'rovlar orasidagi vaqt modeli (DDoS ni aniqlash)", "Модель времени между запросами (обнаружение DDoS)", "Modelling time between requests (DDoS detection)")],
  [dict(q=r"$\int_1^{\infty}\dfrac{dx}{x}$", s=[r"$=\lim\limits_{b\to\infty}[\ln x]_1^b=\lim\ln b$"], a=(r"$\infty$ — uzoqlashadi", r"$\infty$ — расходится", r"$\infty$: diverges"), chk=lambda: integrate(1/x, (x,1,oo)) == oo),
   dict(q=r"$\int_0^{\infty}\dfrac{dx}{1+x^2}$", s=[r"$=\lim\limits_{b\to\infty}[\arctan x]_0^b=\dfrac\pi2-0$"], a=r"$\dfrac\pi2$", chk=lambda: integrate(1/(1+x**2), (x,0,oo)) == pi/2)])

M('3.6', ("Arximed shar hajmi va yuzasini integral g'oyasi bilan topgan. Kepler 1615 yilda vino bochkalari hajmini o'lchash uchun ularni yupqa qatlamlarga bo'lib hisoblagan («Vino bochkalari stereometriyasi»). Nyuton–Leybnits formulasidan keyin hajm, yoy uzunligi va ish uchun umumiy formulalar paydo bo'ldi.",
           "Архимед нашёл объём и площадь шара с помощью идеи интеграла. Кеплер в 1615 году, чтобы измерять объём винных бочек, делил их на тонкие слои («Стереометрия винных бочек»). После формулы Ньютона–Лейбница появились общие формулы для объёма, длины дуги и работы.",
           "Archimedes found the volume and surface of a sphere using the idea of an integral. In 1615 Kepler measured wine barrels by slicing them into thin layers ('Stereometry of wine barrels'). After the Newton–Leibniz formula came general formulas for volume, arc length and work."),
  [("3D modellash, 3D printer: jism hajmi", "3D-моделирование, 3D-печать: объём тела", "3D modelling and printing: volume of a solid"),
   ("Muhandislik: idish, quvur va detallar hajmi va yuzasi", "Инженерия: объём и площадь сосудов, труб и деталей", "Engineering: volume and area of tanks, pipes and parts"),
   ("Kabel va yo'l uzunligi (yoy uzunligi)", "Длина кабеля и дороги (длина дуги)", "Cable and road length (arc length)"),
   ("Fizika: o'zgaruvchan kuch bajargan ish", "Физика: работа переменной силы", "Physics: work done by a varying force")],
  [dict(q=(r"$y=4-x^2$ va $Ox$ o'qi orasidagi yuza", r"Площадь между $y=4-x^2$ и осью $Ox$", r"Area between $y=4-x^2$ and the $x$-axis"), s=[r"$4-x^2=0\Rightarrow x=\pm2$", r"$S=\int_{-2}^{2}(4-x^2)dx=16-\frac{16}{3}$"], a=r"$\dfrac{32}{3}$", chk=lambda: integrate(4-x**2, (x,-2,2)) == Rational(32,3)),
   dict(q=(r"$y=x,\ 0\le x\le3$ ni $Ox$ atrofida aylantirish (konus): $V$", r"Вращение $y=x,\ 0\le x\le3$ вокруг $Ox$ (конус): $V$", r"Rotate $y=x,\ 0\le x\le3$ about $Ox$ (a cone): $V$"), s=[r"$V=\pi\int_0^3x^2dx=\pi\cdot\dfrac{27}{3}$"], a=r"$9\pi$", chk=lambda: pi*integrate(x**2, (x,0,3)) == 9*pi)])
