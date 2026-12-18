"""The plan ("reja") of each topic: its numbered subsections, copied from the table of contents of
the textbook (S. S. Sadaddinova, "Hisob (Calculus)", TATU, 2023, pp. 394-398).

PLAN[id] = [(number, textbook page, (uz, ru, en)), ...]
Topics that the textbook does not split into subsections have an empty list.
The app shows the plan at the top of the Theory panel and under the selected topic in the list,
because the teacher starts every lecture with its plan (review of 2026-12-18, docs/TEACHER_REVIEW.md).
"""

PLAN = {
 '1.1': [
  ('1.1.1', 7,  ("Kompleks sonning geometrik shakli", "Геометрическое изображение комплексного числа", "The geometric form of a complex number")),
  ('1.1.2', 9,  ("Algebraik va trigonometrik shakllar", "Алгебраическая и тригонометрическая формы", "Algebraic and trigonometric forms")),
  ('1.1.3', 11, ("Algebraik shakldagi sonlar ustida amallar", "Действия в алгебраической форме", "Operations in algebraic form")),
  ('1.1.4', 13, ("Trigonometrik shakldagi sonlar ustida amallar", "Действия в тригонометрической форме", "Operations in trigonometric form")),
  ('1.1.5', 16, ("Ko'rsatkichli shakl va amallar. Eyler formulasi", "Показательная форма и действия. Формула Эйлера", "Exponential form and operations. Euler's formula")),
  ('1.1.6', 18, ("Eyler formulasining qo'llanilishi", "Применение формулы Эйлера", "Applications of Euler's formula")),
 ],
 '2.1': [
  ('2.1.1', 24, ("Sonli ketma-ketliklar", "Числовые последовательности", "Number sequences")),
  ('2.1.2', 26, ("Ketma-ketlikning limiti", "Предел последовательности", "The limit of a sequence")),
  ('2.1.3', 31, ("Funksiyaning nuqtadagi va cheksizlikdagi limiti", "Предел функции в точке и на бесконечности", "The limit of a function at a point and at infinity")),
 ],
 '2.2': [],
 '2.3': [
  ('2.3.1', 47, ("Ekvivalent cheksiz kichik funksiyalar va ularni taqqoslash", "Эквивалентные бесконечно малые и их сравнение", "Equivalent infinitesimals and comparing them")),
 ],
 '2.4': [],
 '2.5': [
  ('2.5.1', 57, ("Nuqtadagi hosila. Geometrik va mexanik ma'nosi", "Производная в точке. Геометрический и механический смысл", "The derivative at a point. Its geometric and mechanical meaning")),
  ('2.5.2', 63, ("Funksiyaning differensiallanuvchanligi", "Дифференцируемость функции", "Differentiability")),
  ('2.5.3', 64, ("Hosila hisoblashning asosiy qoidalari", "Основные правила дифференцирования", "The basic rules of differentiation")),
  ('2.5.4', 68, ("Hosilalar jadvali", "Таблица производных", "The table of derivatives")),
  ('2.5.5', 69, ("Murakkab va teskari funksiyaning hosilasi", "Производная сложной и обратной функции", "Derivatives of composite and inverse functions")),
  ('2.5.6', 72, ("Oshkormas va parametrik funksiyalarni differensiallash", "Дифференцирование неявных и параметрических функций", "Implicit and parametric differentiation")),
  ('2.5.7', 77, ("Yuqori tartibli hosilalar", "Производные высших порядков", "Higher-order derivatives")),
 ],
 '2.6': [
  ('2.6.1', 80, ("Funksiyaning differensiali", "Дифференциал функции", "The differential of a function")),
  ('2.6.2', 81, ("Differensialning geometrik ma'nosi", "Геометрический смысл дифференциала", "The geometric meaning of the differential")),
  ('2.6.3', 82, ("Yuqori tartibli differensiallar", "Дифференциалы высших порядков", "Higher-order differentials")),
  ('2.6.4', 86, ("Roll, Lagranj va Koshi teoremalari", "Теоремы Ролля, Лагранжа и Коши", "The theorems of Rolle, Lagrange and Cauchy")),
 ],
 '2.7': [],
 '2.8': [
  ('2.8.1', 94,  ("O'sish va kamayish shartlari", "Условия возрастания и убывания", "Conditions for increase and decrease")),
  ('2.8.2', 96,  ("Ekstremum nuqtalari: zaruriy va yetarli shartlar", "Точки экстремума: необходимые и достаточные условия", "Extremum points: necessary and sufficient conditions")),
  ('2.8.3', 103, ("Kesmadagi eng katta va eng kichik qiymatlar", "Наибольшее и наименьшее значения на отрезке", "Largest and smallest values on an interval")),
  ('2.8.4', 104, ("Ikkinchi hosila bilan tekshirish. Qavariqlik va botiqlik", "Исследование второй производной. Выпуклость и вогнутость", "The second-derivative test. Convexity and concavity")),
  ('2.8.5', 106, ("Egilish nuqtalari va asimptotalar", "Точки перегиба и асимптоты", "Inflection points and asymptotes")),
  ('2.8.6', 112, ("Grafik yasashning umumiy sxemasi", "Общая схема построения графика", "The general plan for sketching a graph")),
 ],
 '2.9': [
  ('2.9.1', 118, ("Masalaning qo'yilishi. Interpolyatsiyalash", "Постановка задачи. Интерполяция", "The problem. Interpolation")),
  ('2.9.2', 120, ("Chiziqli interpolyatsiya", "Линейная интерполяция", "Linear interpolation")),
  ('2.9.3', 121, ("Kvadratik interpolyatsiya", "Квадратичная интерполяция", "Quadratic interpolation")),
  ('2.9.4', 122, ("Lagranj interpolyatsion formulasi", "Интерполяционная формула Лагранжа", "Lagrange's interpolation formula")),
 ],
 '3.1': [
  ('3.1.1', 127, ("Boshlang'ich funksiya. Aniqmas integral", "Первообразная. Неопределённый интеграл", "Antiderivative. The indefinite integral")),
  ('3.1.2', 129, ("Bevosita va differensial belgisi ostiga kiritib integrallash", "Непосредственное интегрирование и подведение под знак дифференциала", "Direct integration and bringing under the differential sign")),
  ('3.1.3', 131, ("O'zgaruvchini almashtirish va bo'laklab integrallash", "Замена переменной и интегрирование по частям", "Substitution and integration by parts")),
 ],
 '3.2': [
  ('3.2.1', 136, ("Kasr-ratsional funksiyani sodda kasrlarga ajratish", "Разложение рациональной дроби на простейшие", "Splitting a rational function into partial fractions")),
  ('3.2.2', 139, ("Noma'lum koeffitsiyentlar usuli", "Метод неопределённых коэффициентов", "The method of undetermined coefficients")),
  ('3.2.3', 141, ("Ba'zi irratsional funksiyalarni integrallash", "Интегрирование некоторых иррациональных функций", "Integrating some irrational functions")),
 ],
 '3.3': [
  ('3.3.1', 144, ("Universal trigonometrik almashtirish", "Универсальная тригонометрическая подстановка", "The universal trigonometric substitution")),
  ('3.3.2', 146, ("Xususiy sodda almashtirishlar", "Частные простые подстановки", "Special simple substitutions")),
  ('3.3.3', 147, ("sin x va cos x darajalarining ko'paytmalari", "Произведения степеней sin x и cos x", "Products of powers of sin x and cos x")),
  ('3.3.4', 148, ("Irratsional ifodalarda trigonometrik almashtirishlar", "Тригонометрические подстановки в иррациональных выражениях", "Trigonometric substitutions in irrational expressions")),
 ],
 '3.4': [
  ('3.4.1', 151, ("Aniq integral va uni hisoblash", "Определённый интеграл и его вычисление", "The definite integral and computing it")),
  ('3.4.2', 152, ("Aniq integralning asosiy xossalari", "Основные свойства определённого интеграла", "The main properties of the definite integral")),
  ('3.4.3', 153, ("O'rta qiymat haqidagi teorema", "Теорема о среднем значении", "The mean value theorem")),
  ('3.4.4', 154, ("Yuqori chegara bo'yicha hosila. Nyuton-Leybnits formulasi", "Производная по верхнему пределу. Формула Ньютона-Лейбница", "The derivative with respect to the upper limit. The Newton-Leibniz formula")),
 ],
 '3.5': [
  ('3.5.1', 157, ("Chegarasi cheksiz xosmas integrallar", "Несобственные интегралы с бесконечными пределами", "Improper integrals with infinite limits")),
  ('3.5.2', 159, ("Chegaralanmagan funksiyaning xosmas integrali", "Несобственный интеграл от неограниченной функции", "Improper integrals of unbounded functions")),
 ],
 '3.6': [
  ('3.6.1', 163, ("Yassi shakl yuzi", "Площадь плоской фигуры", "The area of a plane figure")),
  ('3.6.2', 170, ("Egri chiziq yoyi uzunligi", "Длина дуги кривой", "The arc length of a curve")),
  ('3.6.3', 173, ("Aylanma sirt yuzi", "Площадь поверхности вращения", "The area of a surface of revolution")),
  ('3.6.4', 175, ("Hajmlarni hisoblash", "Вычисление объёмов", "Computing volumes")),
  ('3.6.5', 179, ("Fizikaviy tatbiqlar", "Физические приложения", "Physical applications")),
 ],
 '4.1': [
  ('4.1.1', 184, ("Sonli qatorlar haqida tushunchalar", "Понятия о числовых рядах", "Basic ideas of number series")),
  ('4.1.2', 192, ("Yaqinlashishning zaruriy sharti. Garmonik qator", "Необходимое условие сходимости. Гармонический ряд", "The necessary condition for convergence. The harmonic series")),
  ('4.1.3', 193, ("Musbat hadli qatorlarning yaqinlashish alomatlari", "Признаки сходимости положительных рядов", "Convergence tests for positive series")),
  ('4.1.4', 201, ("Ishorasi almashinuvchi qatorlar. Leybnits alomati", "Знакочередующиеся ряды. Признак Лейбница", "Alternating series. The Leibniz test")),
 ],
 '4.2': [
  ('4.2.1', 208, ("Funksional qatorlar. Tekis yaqinlashish. Veyershtrass alomati", "Функциональные ряды. Равномерная сходимость. Признак Вейерштрасса", "Function series. Uniform convergence. The Weierstrass test")),
  ('4.2.2', 212, ("Darajali qatorlar. Abel teoremasi", "Степенные ряды. Теорема Абеля", "Power series. Abel's theorem")),
  ('4.2.3', 218, ("Teylor va Makloren qatorlari", "Ряды Тейлора и Маклорена", "Taylor and Maclaurin series")),
 ],
 '4.3': [
  ('4.3.1', 224, ("Ortogonal va ortonormal funksiyalar sistemasi", "Ортогональные и ортонормированные системы функций", "Orthogonal and orthonormal systems of functions")),
  ('4.3.2', 228, ("Ortogonal sistema bo'yicha Furye qatoriga yoyish", "Разложение в ряд Фурье по ортогональной системе", "Fourier expansion in an orthogonal system")),
  ('4.3.3', 230, ("2π davrli funksiya uchun Furye qatori. Dirixle teoremasi", "Ряд Фурье для функции периода 2π. Теорема Дирихле", "The Fourier series of a 2π-periodic function. Dirichlet's theorem")),
 ],
 '5.1': [
  ('5.1.1', 237, ("Ko'p o'zgaruvchili funksiyalar. Aniqlanish sohasi", "Функции многих переменных. Область определения", "Functions of several variables. The domain")),
  ('5.1.2', 240, ("Ikki va ko'p o'zgaruvchili funksiya limiti", "Предел функции двух и более переменных", "The limit of a function of two or more variables")),
  ('5.1.3', 243, ("Ikki va ko'p o'zgaruvchili funksiya uzluksizligi", "Непрерывность функции двух и более переменных", "Continuity of a function of two or more variables")),
 ],
 '5.2': [
  ('5.2.1', 247, ("Xususiy va to'liq orttirmalar", "Частные и полное приращения", "Partial and total increments")),
 ],
 '5.3': [
  ('5.3.1', 252, ("Yuqori tartibli xususiy hosilalar va differensiallar", "Частные производные и дифференциалы высших порядков", "Higher-order partial derivatives and differentials")),
  ('5.3.2', 255, ("Murakkab va oshkormas funksiyalarning hosilalari", "Производные сложных и неявных функций", "Derivatives of composite and implicit functions")),
 ],
 '5.4': [
  ('5.4.1', 260, ("Ikki o'zgaruvchili funksiya ekstremumlari", "Экстремумы функции двух переменных", "Extrema of a function of two variables")),
  ('5.4.2', 266, ("Yopiq sohadagi eng katta va eng kichik qiymatlar", "Наибольшее и наименьшее значения в замкнутой области", "Largest and smallest values on a closed region")),
  ('5.4.3', 268, ("Shartli ekstremumlar. Lagranj ko'paytuvchilari usuli", "Условный экстремум. Метод множителей Лагранжа", "Constrained extrema. Lagrange multipliers")),
 ],
 '5.5': [
  ('5.5.1', 273, ("Masalaning qo'yilishi. Optimallashtirish masalalari", "Постановка задачи. Задачи оптимизации", "The problem. Optimization problems")),
  ('5.5.2', 276, ("Optimal yechim topishning Nyuton usuli", "Метод Ньютона поиска оптимума", "Newton's method for the optimum")),
  ('5.5.3', 279, ("Shartsiz optimallashtirish usullari", "Методы безусловной оптимизации", "Unconstrained optimization methods")),
 ],
 '6.1': [
  ('6.1.1', 284, ("Ikki karrali integral ta'rifi", "Определение двойного интеграла", "The definition of the double integral")),
  ('6.1.2', 286, ("Geometrik va mexanik ma'nosi", "Геометрический и механический смысл", "Its geometric and mechanical meaning")),
  ('6.1.3', 287, ("Ikki karrali integralning xossalari", "Свойства двойного интеграла", "Properties of the double integral")),
  ('6.1.4', 289, ("Dekart koordinatalarida hisoblash", "Вычисление в декартовых координатах", "Computing it in Cartesian coordinates")),
  ('6.1.5', 294, ("Integrallash tartibini o'zgartirish", "Изменение порядка интегрирования", "Changing the order of integration")),
 ],
 '6.2': [
  ('6.2.1', 298, ("Qutb koordinatalarida ikki karrali integral", "Двойной интеграл в полярных координатах", "The double integral in polar coordinates")),
 ],
 '6.3': [
  ('6.3.1', 302, ("Geometrik tatbiqlar", "Геометрические приложения", "Geometric applications")),
  ('6.3.2', 306, ("Fizik tatbiqlar", "Физические приложения", "Physical applications")),
 ],
 '6.4': [
  ('6.4.1', 312, ("Dekart koordinatalarida uch karrali integral", "Тройной интеграл в декартовых координатах", "The triple integral in Cartesian coordinates")),
  ('6.4.2', 316, ("Silindrik va sferik koordinatalar", "Цилиндрические и сферические координаты", "Cylindrical and spherical coordinates")),
  ('6.4.3', 319, ("Uch karrali integralning tatbiqlari", "Приложения тройного интеграла", "Applications of the triple integral")),
 ],
 '7.1': [
  ('7.1.1', 324, ("I tur egri chiziqli integral va uning ma'nolari", "Криволинейный интеграл I рода и его смысл", "The line integral of the first kind and its meaning")),
  ('7.1.2', 326, ("I tur integralning xossalari va hisoblanishi", "Свойства и вычисление интеграла I рода", "Properties and computation of the first kind")),
  ('7.1.3', 331, ("II tur egri chiziqli integral va uning ma'nolari", "Криволинейный интеграл II рода и его смысл", "The line integral of the second kind and its meaning")),
  ('7.1.4', 334, ("II tur integralni hisoblash", "Вычисление интеграла II рода", "Computing the second kind")),
  ('7.1.5', 340, ("Grin formulasi", "Формула Грина", "Green's formula")),
 ],
 '7.2': [
  ('7.2.1', 347, ("Sirt va sirt yuzi", "Поверхность и площадь поверхности", "Surfaces and surface area")),
  ('7.2.2', 353, ("I tur sirt integrali va tatbiqlari", "Поверхностный интеграл I рода и приложения", "The surface integral of the first kind and its uses")),
  ('7.2.3', 359, ("II tur sirt integrali va tatbiqlari", "Поверхностный интеграл II рода и приложения", "The surface integral of the second kind and its uses")),
 ],
 '7.3': [
  ('7.3.1', 365, ("Skalyar maydon. Sath sirti va sath chizig'i", "Скалярное поле. Поверхности и линии уровня", "Scalar fields. Level surfaces and level curves")),
  ('7.3.2', 366, ("Yo'nalish bo'yicha hosila. Gradiyent", "Производная по направлению. Градиент", "The directional derivative. The gradient")),
  ('7.3.3', 368, ("Vektor maydon. Vektor maydon oqimi", "Векторное поле. Поток векторного поля", "Vector fields. Flux")),
  ('7.3.4', 372, ("Ostrogradskiy teoremasi. Divergensiya", "Теорема Остроградского. Дивергенция", "The Ostrogradsky theorem. Divergence")),
 ],
 '7.4': [
  ('7.4.1', 375, ("Sirkulyatsiya va uyurma", "Циркуляция и ротор", "Circulation and curl")),
  ('7.4.2', 377, ("Stoks formulasi", "Формула Стокса", "Stokes' formula")),
  ('7.4.3', 383, ("Potensial va solenoidli maydonlar", "Потенциальные и соленоидальные поля", "Potential and solenoidal fields")),
 ],
}
