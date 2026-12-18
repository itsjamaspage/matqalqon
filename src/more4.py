from more3 import *
r_, th_, ph_ = symbols('r theta phi', positive=True)

M('6.1', ("Ikki karrali integrallarni Eyler 1769 yilda tizimli o'rgangan; ular tekis jismlarning yuzasi, massasi va tortishish kuchini hisoblash uchun kerak edi. Fubini 1907 yilda qachon integrallash tartibini almashtirish mumkinligini isbotladi.",
           "Двойные интегралы систематически изучал Эйлер в 1769 году; они были нужны для расчёта площади, массы и притяжения плоских тел. Фубини в 1907 году доказал, когда можно менять порядок интегрирования.",
           "Euler studied double integrals systematically in 1769; they were needed for the area, mass and gravitational pull of flat bodies. Fubini proved in 1907 when the order of integration can be swapped."),
  [("Hajm, massa, ko'p qavatli plastinkalar", "Объём, масса, многослойные пластины", "Volume, mass, layered plates"),
   ("Ehtimollar: ikki tasodifiy kattalikning birgalikdagi ehtimoli", "Вероятность: совместная вероятность двух случайных величин", "Probability: the joint probability of two random variables"),
   ("Geografiya: hudud bo'yicha aholi yoki yog'ingarchilik", "География: население или осадки по территории", "Geography: population or rainfall over a region"),
   ("Tasvirni qayta ishlash: piksellar bo'yicha yig'indi", "Обработка изображений: суммирование по пикселям", "Image processing: summing over pixels")],
  [dict(q=r"$\iint_{[0;2]\times[0;1]}xy^2\,dA$", s=[r"$=\int_0^2x\,dx\cdot\int_0^1y^2dy=2\cdot\dfrac13$"], a=r"$\dfrac23$", chk=lambda: integrate(integrate(x*y**2, (y,0,1)), (x,0,2)) == Rational(2,3)),
   dict(q=(r"$x\ge0,\ y\ge0,\ x+y\le1$ uchburchak yuzi", r"Площадь треугольника $x\ge0,\ y\ge0,\ x+y\le1$", r"Area of the triangle $x\ge0,\ y\ge0,\ x+y\le1$"), s=[r"$S=\int_0^1dx\int_0^{1-x}dy=\int_0^1(1-x)dx$"], a=r"$\dfrac12$", chk=lambda: integrate(integrate(1, (y,0,1-x)), (x,0,1)) == Rational(1,2))])

M('6.2', ("Qutb koordinatalarini Nyuton va Yakob Bernulli (1691) egri chiziqlarni o'rganish uchun ishlatgan. Karrali integralda o'zgaruvchilarni almashtirishni Eyler (1769) va Lagranj (1773) bergan; Yakobian nomi Yakobi (1841) sharafiga qo'yilgan. Doira va aylana shaklidagi sohalarda hisob ancha soddalashadi.",
           "Полярные координаты использовали Ньютон и Якоб Бернулли (1691) для изучения кривых. Замену переменных в кратном интеграле дали Эйлер (1769) и Лагранж (1773); якобиан назван в честь Якоби (1841). Для круглых областей вычисления сильно упрощаются.",
           "Newton and Jacob Bernoulli (1691) used polar coordinates to study curves. Euler (1769) and Lagrange (1773) gave the change of variables in multiple integrals; the Jacobian is named after Jacobi (1841). For round regions the calculation becomes much simpler."),
  [("Radar va sonar: masofa va burchak", "Радар и сонар: расстояние и угол", "Radar and sonar: distance and angle"),
   ("Antenna nurlanish diagrammasi", "Диаграмма направленности антенны", "Antenna radiation patterns"),
   ("Wi-Fi va mobil minora qamrov zonasi", "Зона покрытия Wi-Fi и вышек связи", "Wi-Fi and cell-tower coverage areas"),
   ("Disk, quvur va g'ildirak kabi aylana detallar", "Круглые детали: диски, трубы, колёса", "Round parts: discs, pipes, wheels")],
  [dict(q=r"$\iint_{1\le x^2+y^2\le4}dA$", s=[r"$=\int_0^{2\pi}d\varphi\int_1^2r\,dr=2\pi\cdot\dfrac{4-1}{2}$"], a=r"$3\pi$", chk=lambda: integrate(integrate(r_, (r_,1,2)), (ph_,0,2*pi)) == 3*pi),
   dict(q=r"$\iint_{x^2+y^2\le1}e^{-(x^2+y^2)}dA$", s=[r"$=\int_0^{2\pi}d\varphi\int_0^1e^{-r^2}r\,dr=2\pi\cdot\dfrac{1-e^{-1}}{2}$"], a=r"$\pi\left(1-\dfrac1e\right)\approx1{,}99$", chk=lambda: simplify(integrate(integrate(exp(-r_**2)*r_, (r_,0,1)), (ph_,0,2*pi)) - pi*(1-exp(-1))) == 0)])

M('6.3', ("Og'irlik markazini Arximed richag qonunini o'rganayotganda topgan. Eyler 1765 yilda inersiya momenti tushunchasini kiritdi — aylanayotgan jismlarni tushunish uchun. Ikki karrali integral bu kattaliklarni har qanday shakl va notekis zichlik uchun hisoblashga imkon berdi.",
           "Центр тяжести нашёл Архимед, изучая закон рычага. Эйлер в 1765 году ввёл понятие момента инерции — чтобы понять вращающиеся тела. Двойной интеграл позволил считать эти величины для любой формы и неравномерной плотности.",
           "Archimedes found the centre of gravity while studying the law of the lever. Euler introduced the moment of inertia in 1765 to understand rotating bodies. Double integrals made it possible to compute these for any shape and uneven density."),
  [("Dron, robot va mashinaning muvozanat nuqtasi", "Точка баланса дрона, робота и машины", "The balance point of drones, robots and cars"),
   ("Ko'prik va binolarda mustahkamlik (inersiya momenti)", "Прочность мостов и зданий (момент инерции)", "Strength of bridges and buildings (moment of inertia)"),
   ("Kemasozlik: suzuvchanlik va turg'unlik", "Судостроение: плавучесть и устойчивость", "Shipbuilding: buoyancy and stability"),
   ("Server shkaflari va uskunalarni xavfsiz joylash", "Безопасное размещение серверных стоек и оборудования", "Placing server racks and equipment safely")],
  [dict(q=(r"Doira $r\le1$, zichlik $\rho=r$: massa", r"Круг $r\le1$, плотность $\rho=r$: масса", r"Disk $r\le1$, density $\rho=r$: mass"), s=[r"$m=\int_0^{2\pi}d\varphi\int_0^1r\cdot r\,dr=2\pi\cdot\dfrac13$"], a=r"$\dfrac{2\pi}{3}$", chk=lambda: integrate(integrate(r_**2, (r_,0,1)), (ph_,0,2*pi)) == 2*pi/3),
   dict(q=(r"$[0;1]^2$ kvadrat, $\rho=1$: $I_x$", r"Квадрат $[0;1]^2$, $\rho=1$: $I_x$", r"Square $[0;1]^2$, $\rho=1$: $I_x$"), s=[r"$I_x=\int_0^1dx\int_0^1y^2dy$"], a=r"$\dfrac13$", chk=lambda: integrate(integrate(y**2, (y,0,1)), (x,0,1)) == Rational(1,3))])

M('6.4', ("Lagranj 1773 yilda ellipsoidning tortishish kuchini hisoblash uchun uch karrali integral va sferik koordinatalardan foydalangan. Gauss va Ostrogradskiy keyinchalik ularni elektr va issiqlik nazariyasiga tatbiq qilishdi.",
           "Лагранж в 1773 году использовал тройной интеграл и сферические координаты для расчёта притяжения эллипсоида. Гаусс и Остроградский позже применили их к теории электричества и теплоты.",
           "Lagrange used triple integrals and spherical coordinates in 1773 to compute the gravitational pull of an ellipsoid. Gauss and Ostrogradsky later applied them to the theory of electricity and heat."),
  [("Tibbiyot: KT va MRT tasvirlaridan hajmni o'lchash", "Медицина: измерение объёма по снимкам КТ и МРТ", "Medicine: measuring volume from CT and MRI scans"),
   ("Kosmos: sayyora va sun'iy yo'ldosh massasi, tortishish", "Космос: масса и притяжение планет и спутников", "Space: mass and gravity of planets and satellites"),
   ("3D printer va CAD: detal massasi", "3D-печать и CAD: масса детали", "3D printing and CAD: the mass of a part"),
   ("Meteorologiya: atmosferadagi umumiy namlik", "Метеорология: общая влажность атмосферы", "Meteorology: total moisture in the atmosphere")],
  [dict(q=(r"Silindr $r\le2,\ 0\le z\le3$ hajmi", r"Объём цилиндра $r\le2,\ 0\le z\le3$", r"Volume of the cylinder $r\le2,\ 0\le z\le3$"), s=[r"$V=\int_0^{2\pi}d\varphi\int_0^2r\,dr\int_0^3dz=2\pi\cdot2\cdot3$"], a=r"$12\pi$", chk=lambda: integrate(r_, (z,0,3), (r_,0,2), (ph_,0,2*pi)) == 12*pi),
   dict(q=r"$\iiint_{x^2+y^2+z^2\le1}(x^2+y^2+z^2)\,dV$", s=[r"$=\int_0^{2\pi}d\varphi\int_0^\pi\sin\theta\,d\theta\int_0^1\rho^2\cdot\rho^2d\rho=2\pi\cdot2\cdot\dfrac15$"], a=r"$\dfrac{4\pi}{5}$", chk=lambda: integrate(r_**4*sin(th_), (r_,0,1), (th_,0,pi), (ph_,0,2*pi)) == 4*pi/5)])

M('7.1', ("Egri chiziqli integral fizikada kuchning egri yo'l bo'ylab bajargan ishini hisoblash uchun paydo bo'ldi. Jorj Grin — Nottingemlik tegirmonchi, o'zi o'qib o'rgangan — 1828 yilda elektr va magnetizm haqidagi inshosida o'z formulasini chop etdi.",
           "Криволинейный интеграл появился в физике для расчёта работы силы вдоль кривого пути. Джордж Грин — мельник из Ноттингема, самоучка — опубликовал свою формулу в 1828 году в эссе об электричестве и магнетизме.",
           "The line integral arose in physics to compute the work of a force along a curved path. George Green, a self-taught miller from Nottingham, published his formula in 1828 in an essay on electricity and magnetism."),
  [("Fizika: o'zgaruvchan kuch maydonida ish", "Физика: работа в переменном силовом поле", "Physics: work in a varying force field"),
   ("Egri sim yoki kabel massasi", "Масса изогнутой проволоки или кабеля", "Mass of a bent wire or cable"),
   ("Planimetr: shakl yuzasini chegarasi bo'ylab o'lchash (Grin)", "Планиметр: площадь фигуры по обходу границы (Грин)", "Planimeters: area of a shape by tracing its boundary (Green)"),
   ("Marshrut bo'ylab xarajat (masalan, tarmoq kechikishi)", "Стоимость вдоль маршрута (например, задержка в сети)", "Cost along a route, such as network delay")],
  [dict(q=(r"$\int_Ly\,ds$, $L$: $x^2+y^2=1$, $y\ge0$", r"$\int_Ly\,ds$, $L$: $x^2+y^2=1$, $y\ge0$", r"$\int_Ly\,ds$, $L$: $x^2+y^2=1$, $y\ge0$"), s=[r"$x=\cos t,\ y=\sin t,\ ds=dt,\ 0\le t\le\pi$", r"$=\int_0^\pi\sin t\,dt$"], a=r"$2$", chk=lambda: integrate(sin(t), (t,0,pi)) == 2),
   dict(q=(r"$\vec F=(x,y)$ ning $(0;0)\to(3;4)$ ishi (ixtiyoriy yo'l)", r"Работа $\vec F=(x,y)$ на пути $(0;0)\to(3;4)$ (любой путь)", r"Work of $\vec F=(x,y)$ from $(0;0)$ to $(3;4)$ (any path)"), s=[r"$Q_x'=0=P_y'\Rightarrow u=\dfrac{x^2+y^2}{2}$", r"$=u(3;4)-u(0;0)=\dfrac{25}{2}$"], a=r"$\dfrac{25}{2}$", chk=lambda: ((x**2+y**2)/2).subs({x:3,y:4}) == Rational(25,2))])

M('7.2', ("Sirt integrallari XVIII–XIX asrlarda suyuqlik, issiqlik va elektr oqimlarini o'rganishda paydo bo'ldi. Gauss 1813 yilda tortishish uchun, keyin elektrostatika uchun sirt orqali oqimni ishlatgan. Bu oqim, bosim va nurlanishni hisoblashning asosiy vositasi bo'ldi.",
           "Поверхностные интегралы появились в XVIII–XIX веках при изучении потоков жидкости, тепла и электричества. Гаусс в 1813 году применил поток через поверхность для гравитации, затем для электростатики. Это стало основным инструментом расчёта потоков, давления и излучения.",
           "Surface integrals arose in the 18th–19th centuries from studying flows of fluid, heat and electricity. Gauss used flux through a surface for gravity in 1813, then for electrostatics. It became the main tool for computing flow, pressure and radiation."),
  [("Antenna va radio nurlanish quvvati", "Мощность излучения антенн и радио", "Antenna and radio radiation power"),
   ("Issiqlik almashinuvi: quvur va radiatorlar", "Теплообмен: трубы и радиаторы", "Heat transfer: pipes and radiators"),
   ("Aerodinamika: samolyot qanotiga bosim", "Аэродинамика: давление на крыло самолёта", "Aerodynamics: pressure on an aircraft wing"),
   ("Elektromagnit ekranlash va TEMPEST himoyasi", "Электромагнитное экранирование и защита TEMPEST", "Electromagnetic shielding and TEMPEST protection")],
  [dict(q=(r"Silindrning yon sirti: $r=1,\ 0\le z\le2$", r"Боковая поверхность цилиндра: $r=1,\ 0\le z\le2$", r"Side surface of a cylinder: $r=1,\ 0\le z\le2$"), s=[r"$dS=r\,d\varphi\,dz=d\varphi\,dz$", r"$S=\int_0^{2\pi}d\varphi\int_0^2dz$"], a=r"$4\pi$", chk=lambda: integrate(1, (z,0,2), (ph_,0,2*pi)) == 4*pi),
   dict(q=(r"$\vec F=(0,0,z)$ ning sfera ($R$) orqali oqimi", r"Поток $\vec F=(0,0,z)$ через сферу ($R$)", r"Flux of $\vec F=(0,0,z)$ through a sphere ($R$)"), s=[r"$\mathrm{div}\,\vec F=1$", r"$\Pi=\iiint1\,dV=\dfrac43\pi R^3$"], a=r"$\dfrac43\pi R^3$", chk=lambda: diff(z, z) == 1)])

M('7.3', ("Divergensiya teoremasini Gauss (1813, xususiy hol) va Ostrogradskiy (1826, umumiy holda) isbotlashdi. Gradient, divergensiya va rotor belgilari XIX asr oxirida Maksvell, Gibbs va Xevisayd tufayli vektor analizi sifatida shakllandi — elektromagnetizm tenglamalarini qisqa yozish uchun.",
           "Теорему о дивергенции доказали Гаусс (1813, частный случай) и Остроградский (1826, в общем виде). Обозначения градиента, дивергенции и ротора оформились в конце XIX века в векторный анализ благодаря Максвеллу, Гиббсу и Хевисайду — чтобы коротко записать уравнения электромагнетизма.",
           "Gauss (1813, a special case) and Ostrogradsky (1826, in general) proved the divergence theorem. Gradient, divergence and curl became vector analysis at the end of the 19th century thanks to Maxwell, Gibbs and Heaviside, to write the equations of electromagnetism compactly."),
  [("Ob-havo: bosim gradienti shamol yo'nalishini beradi", "Погода: градиент давления задаёт направление ветра", "Weather: the pressure gradient sets wind direction"),
   ("Gidrologiya: suv manbalari va quyilishlari", "Гидрология: источники и стоки воды", "Hydrology: water sources and sinks"),
   ("Elektr maydoni va zaryadlar (Gauss qonuni)", "Электрическое поле и заряды (закон Гаусса)", "Electric fields and charges (Gauss's law)"),
   ("Tarmoq trafigi: ko'p trafik chiqaradigan «manba» tugunlar", "Сетевой трафик: узлы-«источники» с большим исходящим трафиком", "Network traffic: 'source' nodes sending lots of traffic")],
  [dict(q=r"$\vec F=(x^2,y^2,z^2),\ (1;2;3):\ \mathrm{div}\,\vec F$", s=[r"$\mathrm{div}\,\vec F=2x+2y+2z$", r"$=2+4+6$"], a=r"$12$", chk=lambda: (diff(x**2,x)+diff(y**2,y)+diff(z**2,z)).subs({x:1,y:2,z:3}) == 12),
   dict(q=r"$u=xyz,\ (1;1;1):\ \nabla u,\ |\nabla u|$", s=[r"$\nabla u=(yz,\ xz,\ xy)=(1;1;1)$", r"$|\nabla u|=\sqrt{1+1+1}$"], a=r"$(1;1;1),\ \sqrt3$", chk=lambda: [diff(x*y*z, v).subs({x:1,y:1,z:1}) for v in (x,y,z)] == [1,1,1])])

M('7.4', ("Stoks formulasi birinchi marta 1850 yilda lord Kelvinning Stoksga yozgan xatida paydo bo'lgan; Stoks uni 1854 yilda Kembrijda imtihon savoli sifatida bergan. Maksvell 1865 yilda elektromagnit tenglamalarida rotordan foydalangan — bu radio, generator va transformatorlar nazariyasining asosi.",
           "Формула Стокса впервые появилась в 1850 году в письме лорда Кельвина Стоксу; Стокс дал её как экзаменационную задачу в Кембридже в 1854 году. Максвелл в 1865 году использовал ротор в уравнениях электромагнетизма — это основа теории радио, генераторов и трансформаторов.",
           "Stokes' formula first appeared in 1850 in a letter from Lord Kelvin to Stokes; Stokes set it as an exam question at Cambridge in 1854. Maxwell used curl in his equations of electromagnetism in 1865, the basis of the theory of radio, generators and transformers."),
  [("Elektr generator va transformator (elektromagnit induksiya)", "Электрогенератор и трансформатор (электромагнитная индукция)", "Generators and transformers (electromagnetic induction)"),
   ("Meteorologiya: siklon va tornado aylanishi", "Метеорология: вращение циклонов и торнадо", "Meteorology: the spin of cyclones and tornadoes"),
   ("Aerodinamika: qanot ko'tarish kuchi (sirkulyatsiya)", "Аэродинамика: подъёмная сила крыла (циркуляция)", "Aerodynamics: wing lift (circulation)"),
   ("NFC va simsiz zaryadlash: induksiya orqali ushlab qolish xavfi", "NFC и беспроводная зарядка: риск перехвата через индукцию", "NFC and wireless charging: the risk of interception by induction")],
  [dict(q=r"$\vec F=(y,\ -x,\ 0):\ \mathrm{rot}\,\vec F$", s=[r"$R_y'-Q_z'=0,\ P_z'-R_x'=0$", r"$Q_x'-P_y'=-1-1$"], a=r"$(0;\ 0;\ -2)$", chk=lambda: diff(-x, x) - diff(y, y) == -2),
   dict(q=(r"$\oint y\,dx$, birlik aylana (soat strelkasiga teskari)", r"$\oint y\,dx$, единичная окружность (против часовой)", r"$\oint y\,dx$, unit circle (counter-clockwise)"), s=[(r"Grin: $\iint\left(0-1\right)dA=-\pi$", r"Грин: $\iint\left(0-1\right)dA=-\pi$", r"Green: $\iint\left(0-1\right)dA=-\pi$"), r"$x=\cos t,\ y=\sin t:\ \int_0^{2\pi}\sin t\cdot(-\sin t)\,dt$"], a=r"$-\pi$", chk=lambda: integrate(-sin(t)**2, (t,0,2*pi)) == -pi)])

if __name__ == '__main__':
    bad = 0
    for tid, m in MORE.items():
        for i, e in enumerate(m['ex']):
            try: ok = bool(e['chk']())
            except Exception as er: ok = False; print('ERR', tid, i, er)
            if not ok: bad += 1; print('FAIL', tid, i)
    print(len(MORE), 'topics,', sum(len(m['ex']) for m in MORE.values()), 'new examples,', bad, 'failed')
    raise SystemExit(1 if bad else 0)
