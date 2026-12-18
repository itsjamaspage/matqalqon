# -*- coding: utf-8 -*-
# Additions: worked example card (ex), two more questions (q2), practical class problem (pr)
from .lessons import C, MC, NUM

def P(t, x, steps):
    return dict(t=t, x=x, steps=steps)

ADD = {
# ---------------- SEMESTR I ----------------
(1,"A12"): dict(
 ex=C("Ishlangan misol", r"$\int\left(4x^3-\frac{2}{x}+3e^x\right)dx$<br>**1-qadam.** Har bir hadni alohida integrallaymiz.<br>**2-qadam.** $\int4x^3dx=x^4$, $\int\frac2xdx=2\ln|x|$, $\int3e^xdx=3e^x$.<br>**3-qadam.** Javob: $x^4-2\ln|x|+3e^x+C$.<br>**Tekshirish:** hosilasi $4x^3-\frac2x+3e^x$ — mos keldi."),
 q2=[
  MC(r"$\int(2x+\cos x)\,dx$ = ?", [r"$x^2-\sin x+C$", r"$x^2+\sin x+C$", r"$2+\sin x+C$", r"$x^2+\cos x+C$"], 1,
     r"$\int2x\,dx=x^2$, $\int\cos x\,dx=\sin x$.", {"anti":"2*x+cos(x)","ox":["x**2-sin(x)","x**2+sin(x)","2+sin(x)","x**2+cos(x)"]}),
  MC(r"$\int x^{-3}\,dx$ = ?", [r"$-3x^{-4}+C$", r"$\frac{x^{-2}}{2}+C$", r"$-\frac{1}{2x^2}+C$", r"$-\frac{1}{3x^2}+C$"], 2,
     r"$\frac{x^{-2}}{-2}=-\frac{1}{2x^2}$. Darajaga 1 qo'shib, yangi darajaga bo'lamiz.", {"anti":"x**(-3)","ox":["-3*x**(-4)","x**(-2)/2","-1/(2*x**2)","-1/(3*x**2)"]}),
 ],
 pr=P("Ko'phadni integrallash", r"$\int(x^2+1)^2\,dx$ ni toping va $F(0)=0$ bo'lganda $F(1)$ ni hisoblang.", [
  MC(r"1-qadam. Qavsni oching: $(x^2+1)^2$ = ?", [r"$x^4+1$", r"$x^4+2x^2+1$", r"$x^4+x^2+1$", r"$2x^2+2$"], 1,
     r"$(a+b)^2=a^2+2ab+b^2$.", {"val":"expand((x**2+1)**2)","ox":["x**4+1","x**4+2*x**2+1","x**4+x**2+1","2*x**2+2"],"sym":1}),
  MC(r"2-qadam. $\int(x^4+2x^2+1)\,dx$ = ?", [r"$\frac{x^5}{5}+\frac{2x^3}{3}+x+C$", r"$4x^3+4x+C$", r"$\frac{x^5}{5}+x^3+x+C$", r"$\frac{(x^2+1)^3}{3}+C$"], 0,
     r"Har bir hadga daraja formulasi.", {"anti":"(x**2+1)**2","ox":["x**5/5+2*x**3/3+x","4*x**3+4*x","x**5/5+x**3+x","(x**2+1)**3/3"]}),
  NUM(r"3-qadam. $C=0$ bo'lganda $F(1)$ (0,01 aniqlikda)?", 1.867, 0.01, r"$\frac15+\frac23+1=\frac{28}{15}\approx1{,}867$.", {"val":"Rational(1,5)+Rational(2,3)+1"}),
 ])),

(1,"A13"): dict(
 ex=C("Ishlangan misol: ikki marta bo'laklab", r"$\int x^2e^x\,dx$<br>**1-qadam.** $u=x^2$, $dv=e^xdx$: $\;x^2e^x-\int2xe^x\,dx$.<br>**2-qadam.** $\int2xe^xdx$ ni yana bo'laklaymiz: $2(x-1)e^x$.<br>**3-qadam.** $x^2e^x-2(x-1)e^x=(x^2-2x+2)e^x+C$."),
 q2=[
  MC(r"$\int\cos3x\,dx$ = ?", [r"$3\sin3x+C$", r"$\sin3x+C$", r"$\frac{\sin3x}{3}+C$", r"$-\frac{\sin3x}{3}+C$"], 2,
     r"$u=3x$, $dx=\frac{du}{3}$.", {"anti":"cos(3*x)","ox":["3*sin(3*x)","sin(3*x)","sin(3*x)/3","-sin(3*x)/3"]}),
  MC(r"$\int\ln x\,dx$ = ?", [r"$\frac1x+C$", r"$x\ln x+C$", r"$\frac{\ln^2x}{2}+C$", r"$x\ln x-x+C$"], 3,
     r"$u=\ln x$, $dv=dx$: $x\ln x-\int x\cdot\frac1x\,dx$.", {"anti":"log(x)","ox":["1/x","x*log(x)","log(x)**2/2","x*log(x)-x"]}),
 ],
 pr=P("Ikki marta bo'laklab integrallash", r"$\int x^2e^x\,dx$ ni bosqichma-bosqich hisoblang.", [
  MC(r"1-qadam. $u=x^2$, $dv=e^xdx$ bo'lsa: $\int x^2e^xdx=x^2e^x-\int\,?\,dx$", [r"$xe^x$", r"$2xe^x$", r"$x^2e^x$", r"$2e^x$"], 1,
     r"$du=2x\,dx$, $v=e^x$, demak $\int v\,du=\int2xe^x\,dx$.", {"val":"diff(x**2,x)*exp(x)","ox":["x*exp(x)","2*x*exp(x)","x**2*exp(x)","2*exp(x)"],"sym":1}),
  MC(r"2-qadam. $\int2xe^x\,dx$ = ?", [r"$2xe^x+C$", r"$2(x+1)e^x+C$", r"$2(x-1)e^x+C$", r"$x^2e^x+C$"], 2,
     r"A13 dagi $\int xe^xdx=(x-1)e^x$ natijasini 2 ga ko'paytiramiz.", {"anti":"2*x*exp(x)","ox":["2*x*exp(x)","2*(x+1)*exp(x)","2*(x-1)*exp(x)","x**2*exp(x)"]}),
  MC(r"3-qadam. Yakuniy javob?", [r"$(x^2-2x+2)e^x+C$", r"$(x^2+2x+2)e^x+C$", r"$(x^2-2x)e^x+C$", r"$(x^2-2)e^x+C$"], 0,
     r"$x^2e^x-2(x-1)e^x=(x^2-2x+2)e^x$.", {"anti":"x**2*exp(x)","ox":["(x**2-2*x+2)*exp(x)","(x**2+2*x+2)*exp(x)","(x**2-2*x)*exp(x)","(x**2-2)*exp(x)"]}),
 ])),

(1,"A14"): dict(
 ex=C("Ishlangan misol: toq daraja", r"$\int\sin^3x\,dx$<br>**1-qadam.** $\sin^3x=(1-\cos^2x)\sin x$.<br>**2-qadam.** $u=\cos x$, $du=-\sin x\,dx$: $\;-\int(1-u^2)\,du$.<br>**3-qadam.** $-u+\frac{u^3}{3}=-\cos x+\frac{\cos^3x}{3}+C$."),
 q2=[
  MC(r"$\int\cos^2x\,dx$ = ?", [r"$\frac x2+\frac{\sin2x}{4}+C$", r"$\frac x2-\frac{\sin2x}{4}+C$", r"$\frac{\cos^3x}{3}+C$", r"$\frac{\sin^2x}{2}+C$"], 0,
     r"$\cos^2x=\frac{1+\cos2x}{2}$.", {"anti":"cos(x)**2","ox":["x/2+sin(2*x)/4","x/2-sin(2*x)/4","cos(x)**3/3","sin(x)**2/2"]}),
  MC(r"$\int\operatorname{tg}x\,dx$ = ?", [r"$\ln|\cos x|+C$", r"$\frac{1}{\cos^2x}+C$", r"$\ln|\sin x|+C$", r"$-\ln|\cos x|+C$"], 3,
     r"$\operatorname{tg}x=\frac{\sin x}{\cos x}$, $u=\cos x$, $du=-\sin x\,dx$.", {"anti":"tan(x)","ox":["log(cos(x))","1/cos(x)**2","log(sin(x))","-log(cos(x))"]}),
 ],
 pr=P("Ko'paytmani yig'indiga aylantirish", r"$\int\sin3x\cos x\,dx$ ni toping va $\int_0^{\pi/2}\sin3x\cos x\,dx$ ni hisoblang.", [
  MC(r"1-qadam. $\sin3x\cos x$ = ?", [r"$\frac{\sin4x-\sin2x}{2}$", r"$\frac{\sin4x+\sin2x}{2}$", r"$\sin4x+\sin2x$", r"$\frac{\cos4x+\cos2x}{2}$"], 1,
     r"$\sin a\cos b=\frac{\sin(a+b)+\sin(a-b)}{2}$.", {"val":"sin(3*x)*cos(x)","ox":["(sin(4*x)-sin(2*x))/2","(sin(4*x)+sin(2*x))/2","sin(4*x)+sin(2*x)","(cos(4*x)+cos(2*x))/2"],"sym":1}),
  MC(r"2-qadam. Boshlang'ich funksiya?", [r"$-\frac{\cos4x}{8}-\frac{\cos2x}{4}+C$", r"$\frac{\cos4x}{8}+\frac{\cos2x}{4}+C$", r"$-\frac{\cos4x}{4}-\frac{\cos2x}{2}+C$", r"$\frac{\sin4x}{8}+\frac{\sin2x}{4}+C$"], 0,
     r"$\frac12\int\sin4x\,dx=-\frac{\cos4x}{8}$, $\frac12\int\sin2x\,dx=-\frac{\cos2x}{4}$.", {"anti":"sin(3*x)*cos(x)","ox":["-cos(4*x)/8-cos(2*x)/4","cos(4*x)/8+cos(2*x)/4","-cos(4*x)/4-cos(2*x)/2","sin(4*x)/8+sin(2*x)/4"]}),
  NUM(r"3-qadam. $\int_0^{\pi/2}\sin3x\cos x\,dx$ = ?", 0.5, 0.001, r"$F(\tfrac\pi2)-F(0)=\left(-\tfrac18+\tfrac14\right)-\left(-\tfrac18-\tfrac14\right)=\tfrac12$.", {"val":"integrate(sin(3*x)*cos(x),(x,0,pi/2))"}),
 ])),

(1,"A15"): dict(
 ex=C("Ishlangan misol: ildizdan qutulish", r"$\int\frac{dx}{1+\sqrt x}$<br>**1-qadam.** $t=\sqrt x$, $x=t^2$, $dx=2t\,dt$.<br>**2-qadam.** $\int\frac{2t}{1+t}dt=2\int\left(1-\frac{1}{1+t}\right)dt=2t-2\ln(1+t)$.<br>**3-qadam.** Orqaga qaytamiz: $2\sqrt x-2\ln(1+\sqrt x)+C$."),
 q2=[
  MC(r"$\int\frac{dx}{\sqrt{4-x^2}}$ = ?", [r"$\frac{\arcsin x}{2}+C$", r"$\arcsin\frac x2+C$", r"$\frac12\operatorname{arctg}\frac x2+C$", r"$\sqrt{4-x^2}+C$"], 1,
     r"$\int\frac{dx}{\sqrt{a^2-x^2}}=\arcsin\frac xa+C$.", {"anti":"1/sqrt(4-x**2)","ox":["asin(x)/2","asin(x/2)","atan(x/2)/2","sqrt(4-x**2)"]}),
  MC(r"$\int x\sqrt{x^2+1}\,dx$ = ?", [r"$\frac{2}{3}(x^2+1)^{3/2}+C$", r"$\sqrt{x^2+1}+C$", r"$\frac{(x^2+1)^{3/2}}{3}+C$", r"$\frac{x^2\sqrt{x^2+1}}{2}+C$"], 2,
     r"$u=x^2+1$: $\frac12\int u^{1/2}du=\frac13u^{3/2}$.", {"anti":"x*sqrt(x**2+1)","ox":["Rational(2,3)*(x**2+1)**Rational(3,2)","sqrt(x**2+1)","(x**2+1)**Rational(3,2)/3","x**2*sqrt(x**2+1)/2"]}),
 ],
 pr=P("O'rniga qo'yish bilan ildizdan qutulish", r"$\int\frac{dx}{1+\sqrt x}$ ni hisoblang.", [
  MC(r"1-qadam. $t=\sqrt x$ bo'lsa, $dx$ = ?", [r"$\frac{dt}{2t}$", r"$t\,dt$", r"$2t\,dt$", r"$2\,dt$"], 2,
     r"$x=t^2$ → $dx=2t\,dt$.", {"val":"diff(t**2,t)","ox":["1/(2*t)","t","2*t","2"],"sym":1}),
  MC(r"2-qadam. $\int\frac{2t}{1+t}\,dt$ = ?", [r"$2t-2\ln(1+t)+C$", r"$2\ln(1+t)+C$", r"$t^2-2t+C$", r"$2t+2\ln(1+t)+C$"], 0,
     r"$\frac{2t}{1+t}=2-\frac{2}{1+t}$.", {"anti":"2*x/(1+x)","ox":["2*x-2*log(1+x)","2*log(1+x)","x**2-2*x","2*x+2*log(1+x)"]}),
  MC(r"3-qadam. Yakuniy javob?", [r"$2\sqrt x+2\ln(1+\sqrt x)+C$", r"$2\sqrt x-2\ln(1+\sqrt x)+C$", r"$\ln(1+\sqrt x)+C$", r"$\sqrt x-\ln(1+\sqrt x)+C$"], 1,
     r"$t=\sqrt x$ ni qaytaramiz.", {"anti":"1/(1+sqrt(x))","ox":["2*sqrt(x)+2*log(1+sqrt(x))","2*sqrt(x)-2*log(1+sqrt(x))","log(1+sqrt(x))","sqrt(x)-log(1+sqrt(x))"]}),
 ])),

(1,"A16"): dict(
 ex=C("Ishlangan misol", r"$\int_0^{\pi/2}x\cos x\,dx$<br>**1-qadam.** Boshlang'ich (A13): $F(x)=x\sin x+\cos x$.<br>**2-qadam.** $F\left(\frac\pi2\right)=\frac\pi2\cdot1+0=\frac\pi2$, $F(0)=0+1=1$.<br>**3-qadam.** $\frac\pi2-1\approx0{,}571$."),
 q2=[
  NUM(r"$\int_{-1}^{1}x^3\,dx$ = ?", 0, 0, r"Toq funksiyaning simmetrik oraliqdagi integrali 0 ga teng.", {"val":"integrate(x**3,(x,-1,1))"}),
  NUM(r"$\int_0^4\sqrt x\,dx$ (0,01 aniqlikda)?", 5.333, 0.01, r"$\left[\frac23x^{3/2}\right]_0^4=\frac23\cdot8=\frac{16}{3}$.", {"val":"integrate(sqrt(x),(x,0,4))"}),
 ],
 pr=P("Parabola ostidagi yuza", r"$y=4-x^2$ parabolasi va $Ox$ o'qi orasidagi yuzani toping.", [
  MC(r"1-qadam. Parabola $Ox$ o'qini qayerda kesadi?", [r"$x=\pm4$", r"$x=0$ va $x=4$", r"$x=\pm2$", r"$x=\pm\sqrt2$"], 2,
     r"$4-x^2=0$ → $x=\pm2$.", {"py":"set(solve(4-x**2,x))=={-2,2}"}),
  NUM(r"2-qadam. $\int_0^2(4-x^2)\,dx$ (0,01 aniqlikda)?", 5.333, 0.01, r"$8-\frac83=\frac{16}3$.", {"val":"integrate(4-x**2,(x,0,2))"}),
  NUM(r"3-qadam. Simmetriyadan foydalanib, butun yuza (0,01 aniqlikda)?", 10.667, 0.01, r"$2\cdot\frac{16}{3}=\frac{32}{3}\approx10{,}667$.", {"val":"integrate(4-x**2,(x,-2,2))"}),
 ])),

(1,"A17"): dict(
 ex=C("Ishlangan misol: II tur xosmas integral", r"$\int_0^1\frac{dx}{\sqrt x}$ — funksiya $x=0$ da cheksiz.<br>**1-qadam.** $\lim_{a\to0^+}\int_a^1x^{-1/2}dx$.<br>**2-qadam.** $\left[2\sqrt x\right]_a^1=2-2\sqrt a$.<br>**3-qadam.** $a\to0$: limit $2$. Integral yaqinlashadi."),
 q2=[
  NUM(r"$\int_0^1\frac{dx}{\sqrt x}$ = ?", 2, 0, r"$\lim_{a\to0^+}(2-2\sqrt a)=2$.", {"val":"integrate(1/sqrt(x),(x,0,1))"}),
  MC(r"$\int_1^\infty\frac{dx}{x^p}$ qachon yaqinlashadi?", [r"$p>1$", r"$p\ge1$", r"$p<1$", r"Har doim"], 0,
     r"$p=1$ da $\ln b\to\infty$. $p>1$ da $\frac{1}{p-1}$.", {"py":"integrate(1/x**2,(x,1,oo))==1 and integrate(1/x,(x,1,oo))==oo and integrate(1/sqrt(x),(x,1,oo))==oo"}),
 ],
 pr=P("Hujumlar orasidagi vaqt", r"Serverga hujum urinishlari soatiga o'rtacha $\lambda=0{,}5$ marta keladi. Urinishlar orasidagi vaqt zichligi $p(x)=0{,}5e^{-0{,}5x}$.", [
  NUM(r"1-qadam. O'rtacha kutish vaqti $\int_0^\infty x\cdot0{,}5e^{-0{,}5x}dx$ (soat)?", 2, 0, r"$\frac1\lambda=2$ soat.", {"val":"integrate(x*Rational(1,2)*exp(-x/2),(x,0,oo))"}),
  NUM(r"2-qadam. Keyingi urinish 1 soat ichida kelish ehtimoli (0,01 aniqlikda)?", 0.393, 0.01, r"$1-e^{-0{,}5}\approx0{,}393$.", {"val":"integrate(Rational(1,2)*exp(-x/2),(x,0,1))"}),
  NUM(r"3-qadam. 4 soat davomida birorta ham urinish bo'lmaslik ehtimoli $\int_4^\infty p(x)dx$ (0,01 aniqlikda)?", 0.135, 0.01, r"$e^{-2}\approx0{,}135$.", {"val":"integrate(Rational(1,2)*exp(-x/2),(x,4,oo))"}),
 ])),

(1,"A18"): dict(
 ex=C("Ishlangan misol", r"$y=x^2$ va $y=2x$ orasidagi yuza.<br>**1-qadam.** Kesishish: $x^2=2x$ → $x=0$, $x=2$.<br>**2-qadam.** Oraliqda $2x\ge x^2$.<br>**3-qadam.** $S=\int_0^2(2x-x^2)dx=4-\frac83=\frac43$."),
 q2=[
  MC(r"$y=x^2$ va $y=2x$ orasidagi yuza?", [r"$\frac83$", r"$\frac43$", r"$2$", r"$4$"], 1,
     r"$\int_0^2(2x-x^2)dx=\frac43$.", {"val":"integrate(2*x-x**2,(x,0,2))","ox":["Rational(8,3)","Rational(4,3)","2","4"]}),
  NUM(r"$\sin x$ ning $[0;\pi]$ dagi o'rtacha qiymati (0,01 aniqlikda)?", 0.637, 0.01, r"$\frac1\pi\int_0^\pi\sin x\,dx=\frac2\pi\approx0{,}637$.", {"val":"integrate(sin(x),(x,0,pi))/pi"}),
 ],
 pr=P("Server trafigi", r"Trafik tezligi $r(t)=3t^2$ GB/soat, $0\le t\le2$ soat.", [
  NUM(r"1-qadam. Jami trafik $\int_0^2 3t^2dt$ (GB)?", 8, 0, r"$[t^3]_0^2=8$.", {"val":"integrate(3*t**2,(t,0,2))"}),
  NUM(r"2-qadam. O'rtacha tezlik (GB/soat)?", 4, 0, r"$\frac{8}{2}=4$.", {"val":"integrate(3*t**2,(t,0,2))/2"}),
  NUM(r"3-qadam. Qaysi $t$ da oniy tezlik o'rtachaga teng (0,01 aniqlikda)?", 1.155, 0.01, r"$3t^2=4$ → $t=\frac{2}{\sqrt3}\approx1{,}155$ (o'rta qiymat teoremasi).", {"val":"2/sqrt(3)"}),
 ])),

# ---------------- SEMESTR II ----------------
(2,"A1"): dict(
 ex=C("Ishlangan misol: sath chiziqlari", r"**1.** $f=x^2+y^2$, $f=4$ → aylana, radius 2.<br>**2.** $f=x-y$, $f=c$ → to'g'ri chiziqlar $y=x-c$.<br>**3.** $f=x^2+4y^2$, $f=4$ → ellips: $\frac{x^2}{4}+y^2=1$."),
 q2=[
  MC(r"$f=x^2+4y^2$ ning sath chiziqlari?", [r"Aylanalar", r"Ellipslar", r"To'g'ri chiziqlar", r"Parabolalar"], 1,
     r"$x^2+4y^2=c$ → $\frac{x^2}{c}+\frac{y^2}{c/4}=1$: yarim o'qlar har xil.", {"py":"(x**2+4*y**2).subs({x:2,y:0})==(x**2+4*y**2).subs({x:0,y:1})"}),
  NUM(r"$\lim_{(x,y)\to(0,2)}\frac{\sin(xy)}{x}$ = ?", 2, 0, r"$\frac{\sin(xy)}{xy}\cdot y\to1\cdot2=2$.", {"val":"limit(sin(2*x)/x,x,0)"}),
 ],
 pr=P("Yarim shar funksiyasi", r"$f(x,y)=\sqrt{9-x^2-y^2}$.", [
  NUM(r"1-qadam. Aniqlanish sohasi — doira. Uning radiusi?", 3, 0, r"$x^2+y^2\le9$.", {"val":"sqrt(9)"}),
  NUM(r"2-qadam. $f(1,2)$ = ?", 2, 0, r"$\sqrt{9-1-4}=2$.", {"val":"sqrt(9-1-4)"}),
  NUM(r"3-qadam. $f=2$ sath chizig'i — aylana. Radiusi (0,01 aniqlikda)?", 2.236, 0.01, r"$9-x^2-y^2=4$ → $x^2+y^2=5$, $r=\sqrt5$.", {"val":"sqrt(5)"}),
 ])),

(2,"A2"): dict(
 ex=C("Ishlangan misol: aralash hosila", r"$f=x^3y^2$<br>**1-qadam.** $f_x=3x^2y^2$.<br>**2-qadam.** $f_{xy}=(3x^2y^2)_y=6x^2y$.<br>**3-qadam.** Tekshirish: $f_y=2x^3y$, $f_{yx}=6x^2y$. Teng — Shvars teoremasi."),
 q2=[
  MC(r"$f=x^3y^2$. $f_{xy}$ = ?", [r"$3x^2y^2$", r"$6xy$", r"$6x^2y$", r"$2x^3y$"], 2,
     r"Avval $x$, keyin $y$ bo'yicha.", {"val":"diff(x**3*y**2,x,y)","ox":["3*x**2*y**2","6*x*y","6*x**2*y","2*x**3*y"],"sym":1}),
  NUM(r"$f=\ln(x^2+y^2)$. $f_x(1,1)$ = ?", 1, 0, r"$f_x=\frac{2x}{x^2+y^2}=\frac22=1$.", {"val":"diff(log(x**2+y**2),x).subs({x:1,y:1})"}),
 ],
 pr=P("To'la differensial bilan taxminiy hisoblash", r"$\sqrt{3{,}02^2+3{,}97^2}$ ni $f=\sqrt{x^2+y^2}$, $(3;4)$ nuqta orqali taxminlang.", [
  NUM(r"1-qadam. $f_x(3,4)$ = ?", 0.6, 0.001, r"$\frac{x}{\sqrt{x^2+y^2}}=\frac35$.", {"val":"diff(sqrt(x**2+y**2),x).subs({x:3,y:4})"}),
  NUM(r"2-qadam. $f_y(3,4)$ = ?", 0.8, 0.001, r"$\frac{y}{\sqrt{x^2+y^2}}=\frac45$.", {"val":"diff(sqrt(x**2+y**2),y).subs({x:3,y:4})"}),
  NUM(r"3-qadam. $f\approx5+f_x\cdot0{,}02+f_y\cdot(-0{,}03)$ = ? (0,001 aniqlikda)", 4.988, 0.001, r"$5+0{,}012-0{,}024=4{,}988$. Aniq qiymat $4{,}98812$.", {"val":"5+Rational(3,5)*Rational(2,100)+Rational(4,5)*Rational(-3,100)"}),
 ])),

(2,"A3"): dict(
 ex=C("Ishlangan misol", r"$z=e^x\sin y$, $x=st$, $y=s+t$. $\frac{\partial z}{\partial s}$ = ?<br>**1-qadam.** $z_x=e^x\sin y$, $z_y=e^x\cos y$.<br>**2-qadam.** $x_s=t$, $y_s=1$.<br>**3-qadam.** $\frac{\partial z}{\partial s}=e^{st}\big(t\sin(s+t)+\cos(s+t)\big)$."),
 q2=[
  MC(r"$z=x^2y$, $x=\cos t$, $y=\sin t$. $\frac{dz}{dt}$ = ?", [r"$\cos^3t-2\cos t\sin^2t$", r"$2\cos t\sin t$", r"$-2\cos t\sin t$", r"$\cos^3t$"], 0,
     r"$2xy\cdot(-\sin t)+x^2\cos t$.", {"val":"diff(cos(t)**2*sin(t),t)","ox":["cos(t)**3-2*cos(t)*sin(t)**2","2*cos(t)*sin(t)","-2*cos(t)*sin(t)","cos(t)**3"],"sym":1}),
  NUM(r"$xy+y^2=2$. $(1;1)$ nuqtada $\frac{dy}{dx}$ (0,01 aniqlikda)?", -0.333, 0.01, r"$-\frac{F_x}{F_y}=-\frac{y}{x+2y}=-\frac13$.", {"val":"-Rational(1,3)"}),
 ],
 pr=P("O'zgaruvchan silindr", r"Silindr radiusi $0{,}1$ sm/s tezlikda o'smoqda, balandligi $0{,}2$ sm/s tezlikda kamaymoqda. $r=2$, $h=5$ bo'lganda hajm qanday tezlikda o'zgaradi? ($V=\pi r^2h$)", [
  MC(r"1-qadam. $\frac{\partial V}{\partial r}$ ($r=2,h=5$)?", [r"$4\pi$", r"$10\pi$", r"$20\pi$", r"$5\pi$"], 2,
     r"$2\pi rh=20\pi$.", {"val":"diff(pi*r**2*z,r).subs({r:2,z:5})","ox":["4*pi","10*pi","20*pi","5*pi"]}),
  MC(r"2-qadam. $\frac{\partial V}{\partial h}$?", [r"$4\pi$", r"$20\pi$", r"$2\pi$", r"$10\pi$"], 0,
     r"$\pi r^2=4\pi$.", {"val":"diff(pi*r**2*z,z).subs({r:2,z:5})","ox":["4*pi","20*pi","2*pi","10*pi"]}),
  NUM(r"3-qadam. $\frac{dV}{dt}$ (sm³/s, 0,01 aniqlikda)?", 3.770, 0.01, r"$20\pi\cdot0{,}1+4\pi\cdot(-0{,}2)=1{,}2\pi\approx3{,}770$.", {"val":"20*pi*Rational(1,10)+4*pi*Rational(-2,10)"}),
 ])),

(2,"A4"): dict(
 ex=C("Ishlangan misol", r"$f=x^3-3x+y^2$<br>**1-qadam.** $f_x=3x^2-3=0$ → $x=\pm1$; $f_y=2y=0$ → $y=0$.<br>**2-qadam.** $f_{xx}=6x$, $f_{yy}=2$, $f_{xy}=0$.<br>**3-qadam.** $(1;0)$: $D=12>0$, $f_{xx}>0$ → minimum, $f=-2$. $(-1;0)$: $D=-12<0$ → egar nuqta."),
 q2=[
  MC(r"$f=x^3-3x+y^2$ uchun $(-1;0)$ nuqta?", [r"Minimum", r"Maksimum", r"Egar nuqta", r"Statsionar emas"], 2,
     r"$D=6x\cdot2=-12<0$.", {"py":"(diff(x**3-3*x+y**2,x,2)*diff(x**3-3*x+y**2,y,2)-diff(x**3-3*x+y**2,x,y)**2).subs({x:-1,y:0})<0"}),
  NUM(r"Shu funksiyaning lokal minimum qiymati?", -2, 0, r"$f(1,0)=1-3=-2$.", {"val":"(x**3-3*x+y**2).subs({x:1,y:0})"}),
 ],
 pr=P("Ikki o'zgaruvchili funksiya ekstremumi", r"$f=x^2+xy+y^2-3x$ ning ekstremumini toping.", [
  MC(r"1-qadam. Statsionar nuqta?", [r"$(1;1)$", r"$(2;-1)$", r"$(3;0)$", r"$(-1;2)$"], 1,
     r"$2x+y-3=0$, $x+2y=0$ → $x=2$, $y=-1$.", {"py":"solve([diff(x**2+x*y+y**2-3*x,x),diff(x**2+x*y+y**2-3*x,y)],[x,y])=={x:2,y:-1}"}),
  NUM(r"2-qadam. $D=f_{xx}f_{yy}-f_{xy}^2$ = ?", 3, 0, r"$2\cdot2-1=3>0$, $f_{xx}>0$ → minimum.", {"val":"diff(x**2+x*y+y**2-3*x,x,2)*diff(x**2+x*y+y**2-3*x,y,2)-diff(x**2+x*y+y**2-3*x,x,y)**2"}),
  NUM(r"3-qadam. Minimum qiymati?", -3, 0, r"$4-2+1-6=-3$.", {"val":"(x**2+x*y+y**2-3*x).subs({x:2,y:-1})"}),
 ])),

(2,"A5"): dict(
 ex=C("Ishlangan misol", r"Perimetri 20 bo'lgan to'g'ri to'rtburchakning eng katta yuzasi.<br>**1-qadam.** $f=xy$, $g=2x+2y-20=0$.<br>**2-qadam.** $\nabla f=\lambda\nabla g$: $y=2\lambda$, $x=2\lambda$ → $x=y$.<br>**3-qadam.** $4x=20$ → $x=y=5$, $S=25$. Javob — kvadrat."),
 q2=[
  NUM(r"$x+y=2$ sharti ostida $x^2+y^2$ ning minimumi?", 2, 0, r"$x=y=1$: $1+1=2$.", {"val":"minimum(x**2+(2-x)**2,x)"}),
  MC(r"Ikki natijali hodisa (bit) entropiyasi $H=-p\log_2p-(1-p)\log_2(1-p)$ qachon eng katta?", [r"$p=1$", r"$p=\frac12$", r"$p=0$", r"$p=\frac14$"], 1,
     r"$H'(p)=0$ → $p=\frac12$, $H=1$ bit.", {"py":"simplify(diff(-x*log(x,2)-(1-x)*log(1-x,2),x).subs(x,Rational(1,2)))==0"}),
 ],
 pr=P("Aylanadagi maksimum", r"$x^2+y^2=8$ ($x,y>0$) sharti ostida $f=xy$ ning maksimumi.", [
  MC(r"1-qadam. Lagranj sistemasi $y=2\lambda x$, $x=2\lambda y$ dan nima kelib chiqadi?", [r"$x=-y$", r"$x=2y$", r"$x=y$", r"$y=0$"], 2,
     r"Tenglamalarni bo'lsak $\frac yx=\frac xy$ → $x^2=y^2$, musbatlarda $x=y$.", {"py":"maximum((sqrt(8-x**2)*x),x,Interval(0,sqrt(8)))==4 and sqrt(8-2**2)==2"}),
  NUM(r"2-qadam. $x$ = ?", 2, 0, r"$2x^2=8$ → $x=2$.", {"val":"sqrt(4)"}),
  NUM(r"3-qadam. Maksimum qiymat?", 4, 0, r"$2\cdot2=4$.", {"val":"maximum(x*sqrt(8-x**2),x,Interval(0,sqrt(8)))"}),
 ])),

(2,"A6"): dict(
 ex=C("Ishlangan misol", r"$\iint_D(x+2y)\,dA$, $D=[0;2]\times[0;1]$<br>**1-qadam.** Ichki: $\int_0^1(x+2y)dy=x+1$.<br>**2-qadam.** Tashqi: $\int_0^2(x+1)dx=2+2$.<br>**3-qadam.** Javob: $4$."),
 q2=[
  NUM(r"$\int_0^1\int_0^2xy^2\,dx\,dy$ (0,01 aniqlikda)?", 0.667, 0.01, r"$\int_0^2x\,dx\cdot\int_0^1y^2dy=2\cdot\frac13$.", {"val":"integrate(x*y**2,(x,0,2),(y,0,1))"}),
  NUM(r"$\int_0^\pi\int_0^1y\sin x\,dy\,dx$ = ?", 1, 0, r"$\frac12\cdot2=1$.", {"val":"integrate(y*sin(x),(y,0,1),(x,0,pi))"}),
 ],
 pr=P("Ehtimollik — ikki o'lchovli integral", r"$X,Y$ — $[0;1]$ da tekis taqsimlangan mustaqil sonlar. $P(Y\le X^2)$ ni toping.", [
  MC(r"1-qadam. To'g'ri integral?", [r"$\int_0^1\int_{x^2}^1dy\,dx$", r"$\int_0^1\int_0^{x}dy\,dx$", r"$\int_0^1\int_0^{x^2}dy\,dx$", r"$\int_0^1\int_0^{\sqrt x}dy\,dx$"], 2,
     r"Har bir $x$ uchun $y$ 0 dan $x^2$ gacha.", {"val":"Rational(1,3)","ox":["integrate(1,(y,x**2,1),(x,0,1))","integrate(1,(y,0,x),(x,0,1))","integrate(1,(y,0,x**2),(x,0,1))","integrate(1,(y,0,sqrt(x)),(x,0,1))"]}),
  NUM(r"2-qadam. $P(Y\le X^2)$ (0,01 aniqlikda)?", 0.333, 0.01, r"$\int_0^1x^2dx=\frac13$.", {"val":"integrate(1,(y,0,x**2),(x,0,1))"}),
  NUM(r"3-qadam. $P(Y>X^2)$ (0,01 aniqlikda)?", 0.667, 0.01, r"$1-\frac13=\frac23$.", {"val":"1-Rational(1,3)"}),
 ])),

(2,"A7"): dict(
 ex=C("Ishlangan misol: tartibni almashtirish", r"$\int_0^1\int_x^1e^{y^2}dy\,dx$ — ichki integral elementar funksiya bilan olinmaydi.<br>**1-qadam.** Soha: $0\le x\le y\le1$.<br>**2-qadam.** $\int_0^1\int_0^ye^{y^2}dx\,dy=\int_0^1ye^{y^2}dy$.<br>**3-qadam.** $\frac{e-1}{2}\approx0{,}859$."),
 q2=[
  NUM(r"$\iint_{x^2+y^2\le4}dA$ (0,01 aniqlikda)?", 12.566, 0.01, r"$\int_0^{2\pi}\int_0^2r\,dr\,d\theta=4\pi$.", {"val":"integrate(r,(r,0,2),(t,0,2*pi))"}),
  NUM(r"$\int_0^1\int_x^1e^{y^2}dy\,dx$ (0,01 aniqlikda)?", 0.859, 0.01, r"Tartibni almashtirib: $\frac{e-1}{2}$.", {"val":"integrate(exp(y**2),(x,0,y),(y,0,1))"}),
 ],
 pr=P("Qutb koordinatalari", r"$\iint_D(x^2+y^2)\,dA$, $D: x^2+y^2\le1$.", [
  MC(r"1-qadam. Qutb koordinatalarida $(x^2+y^2)\,dA$ = ?", [r"$r^2\,dr\,d\theta$", r"$r^3\,dr\,d\theta$", r"$r\,dr\,d\theta$", r"$r^2\sin\theta\,dr\,d\theta$"], 1,
     r"$x^2+y^2=r^2$, $dA=r\,dr\,d\theta$.", {"val":"(r*cos(t))**2*r+(r*sin(t))**2*r","ox":["r**2","r**3","r","r**2*sin(t)"],"sym":1}),
  NUM(r"2-qadam. $\int_0^1r^3dr$ = ?", 0.25, 0.001, r"$\frac14$.", {"val":"integrate(r**3,(r,0,1))"}),
  NUM(r"3-qadam. Javob (0,01 aniqlikda)?", 1.571, 0.01, r"$2\pi\cdot\frac14=\frac\pi2$.", {"val":"integrate(r**3,(r,0,1),(t,0,2*pi))"}),
 ])),

(2,"A8"): dict(
 ex=C("Ishlangan misol: massa", r"Quti $[0;2]\times[0;1]\times[0;3]$, zichlik $\rho=z$.<br>**1-qadam.** $m=\int_0^2\int_0^1\int_0^3z\,dz\,dy\,dx$.<br>**2-qadam.** Ichki: $\frac{9}{2}$. Keyin $\cdot1\cdot2$.<br>**3-qadam.** $m=9$."),
 q2=[
  NUM(r"$\iiint_{[0,1]^3}x^2\,dV$ (0,01 aniqlikda)?", 0.333, 0.01, r"$\frac13\cdot1\cdot1$.", {"val":"integrate(x**2,(z,0,1),(y,0,1),(x,0,1))"}),
  NUM(r"Quti $[0;2]\times[0;1]\times[0;3]$, $\rho=z$. Massa?", 9, 0, r"$\frac92\cdot2=9$.", {"val":"integrate(z,(z,0,3),(y,0,1),(x,0,2))"}),
 ],
 pr=P("Sirt ostidagi jism", r"$z=4-x^2-y^2$ sirti ostida, $[0;1]^2$ kvadrat ustidagi jism.", [
  NUM(r"1-qadam. $\int_0^1\int_0^1x^2\,dy\,dx$ (0,01 aniqlikda)?", 0.333, 0.01, r"$\frac13$.", {"val":"integrate(x**2,(y,0,1),(x,0,1))"}),
  NUM(r"2-qadam. Hajm $\iint(4-x^2-y^2)dA$ (0,01 aniqlikda)?", 3.333, 0.01, r"$4-\frac13-\frac13=\frac{10}3$.", {"val":"integrate(4-x**2-y**2,(y,0,1),(x,0,1))"}),
  NUM(r"3-qadam. Zichlik $\rho=2$ bo'lsa, massa (0,01 aniqlikda)?", 6.667, 0.01, r"$2\cdot\frac{10}{3}=\frac{20}3$.", {"val":"2*integrate(4-x**2-y**2,(y,0,1),(x,0,1))"}),
 ])),

(2,"A9"): dict(
 ex=C("Ishlangan misol: shar qatlami", r"$1\le\rho\le2$ qatlam hajmi.<br>**1-qadam.** $\int_0^{2\pi}d\theta=2\pi$, $\int_0^\pi\sin\varphi\,d\varphi=2$.<br>**2-qadam.** $\int_1^2\rho^2d\rho=\frac73$.<br>**3-qadam.** $V=2\pi\cdot2\cdot\frac73=\frac{28\pi}{3}$."),
 q2=[
  NUM(r"$\int_0^\pi\sin\varphi\,d\varphi$ = ?", 2, 0, r"$[-\cos\varphi]_0^\pi=2$.", {"val":"integrate(sin(y),(y,0,pi))"}),
  MC(r"$1\le\rho\le2$ shar qatlami hajmi?", [r"$\frac{4\pi}{3}$", r"$\frac{32\pi}{3}$", r"$\frac{28\pi}{3}$", r"$\frac{7\pi}{3}$"], 2,
     r"$\frac43\pi(8-1)$.", {"val":"integrate(r**2*sin(y),(r,1,2),(y,0,pi),(t,0,2*pi))","ox":["4*pi/3","32*pi/3","28*pi/3","7*pi/3"]}),
 ],
 pr=P("Silindr massasi", r"Silindr $r\le2$, $0\le z\le3$, zichlik $\rho=r$ (o'qdan masofa).", [
  MC(r"1-qadam. Integral ostidagi ifoda (yakobian bilan)?", [r"$r$", r"$1$", r"$r^2$", r"$r^3$"], 2,
     r"$\rho\cdot r=r\cdot r=r^2$.", {"val":"r*r","ox":["r","1","r**2","r**3"],"sym":1}),
  NUM(r"2-qadam. $\int_0^2r^2dr$ (0,01 aniqlikda)?", 2.667, 0.01, r"$\frac83$.", {"val":"integrate(r**2,(r,0,2))"}),
  NUM(r"3-qadam. Massa (0,1 aniqlikda)?", 50.27, 0.1, r"$\frac83\cdot2\pi\cdot3=16\pi\approx50{,}27$.", {"val":"integrate(r**2,(r,0,2),(t,0,2*pi),(z,0,3))"}),
 ])),

(2,"A10"): dict(
 ex=C("Ishlangan misol: uchburchak markazi", r"$0\le y\le x\le1$ uchburchak, $\rho=1$.<br>**1-qadam.** $m=\frac12$.<br>**2-qadam.** $\iint x\,dA=\frac13$, $\iint y\,dA=\frac16$.<br>**3-qadam.** $\bar x=\frac{1/3}{1/2}=\frac23$, $\bar y=\frac{1/6}{1/2}=\frac13$."),
 q2=[
  MC(r"$0\le y\le x\le1$ uchburchakning og'irlik markazi?", [r"$\left(\frac12;\frac12\right)$", r"$\left(\frac23;\frac13\right)$", r"$\left(\frac13;\frac23\right)$", r"$\left(\frac13;\frac13\right)$"], 1,
     r"Uchlar o'rtachasi: $\left(\frac{0+1+1}{3};\frac{0+0+1}{3}\right)$.", {"py":"integrate(x,(y,0,x),(x,0,1))/integrate(1,(y,0,x),(x,0,1))==Rational(2,3) and integrate(y,(y,0,x),(x,0,1))/integrate(1,(y,0,x),(x,0,1))==Rational(1,3)"}),
  NUM(r"$X,Y$ — $[0;1]$ da tekis va mustaqil. $E[X+Y]$ = ?", 1, 0, r"$\frac12+\frac12$.", {"val":"integrate(x+y,(y,0,1),(x,0,1))"}),
 ],
 pr=P("Birgalikdagi zichlik", r"$p(x,y)=4xy$, $(x,y)\in[0;1]^2$.", [
  NUM(r"1-qadam. $\iint p\,dA$ = ? (zichlik bo'lishi uchun 1 bo'lishi kerak)", 1, 0, r"$4\cdot\frac12\cdot\frac12=1$.", {"val":"integrate(4*x*y,(y,0,1),(x,0,1))"}),
  NUM(r"2-qadam. $E[X]=\iint x\,p\,dA$ (0,01 aniqlikda)?", 0.667, 0.01, r"$4\cdot\frac13\cdot\frac12=\frac23$.", {"val":"integrate(x*4*x*y,(y,0,1),(x,0,1))"}),
  NUM(r"3-qadam. $P\left(X\le\frac12,\,Y\le\frac12\right)$ (0,001 aniqlikda)?", 0.0625, 0.001, r"$4\cdot\frac18\cdot\frac18=\frac1{16}$.", {"val":"integrate(4*x*y,(y,0,Rational(1,2)),(x,0,Rational(1,2)))"}),
 ])),

(2,"A11"): dict(
 ex=C("Ishlangan misol: sim massasi", r"Yarim aylana $x=\cos t$, $y=\sin t$, $0\le t\le\pi$, zichlik $\rho=y$.<br>**1-qadam.** $ds=\sqrt{\sin^2t+\cos^2t}\,dt=dt$.<br>**2-qadam.** $m=\int_0^\pi\sin t\,dt$.<br>**3-qadam.** $m=2$."),
 q2=[
  NUM(r"Yarim aylana sim ($\rho=y$) massasi?", 2, 0, r"$\int_0^\pi\sin t\,dt=2$.", {"val":"integrate(sin(t),(t,0,pi))"}),
  NUM(r"$y=2x$ chizig'ining $0\le x\le1$ dagi uzunligi (0,01 aniqlikda)?", 2.236, 0.01, r"$\int_0^1\sqrt{1+4}\,dx=\sqrt5$.", {"val":"integrate(sqrt(1+4),(x,0,1))"}),
 ],
 pr=P("Vint chizig'i", r"$x=\cos t$, $y=\sin t$, $z=t$, $0\le t\le2\pi$.", [
  NUM(r"1-qadam. $|\vec r\,'(t)|$ (0,01 aniqlikda)?", 1.414, 0.01, r"$\sqrt{\sin^2t+\cos^2t+1}=\sqrt2$.", {"val":"sqrt(2)"}),
  NUM(r"2-qadam. Uzunlik (0,01 aniqlikda)?", 8.886, 0.01, r"$2\pi\sqrt2\approx8{,}886$.", {"val":"integrate(sqrt(2),(t,0,2*pi))"}),
  NUM(r"3-qadam. $\int_Lz\,ds$ (0,1 aniqlikda)?", 27.92, 0.1, r"$\sqrt2\int_0^{2\pi}t\,dt=2\sqrt2\pi^2\approx27{,}92$.", {"val":"integrate(t*sqrt(2),(t,0,2*pi))"}),
 ])),

(2,"A12"): dict(
 ex=C("Ishlangan misol: Grin formulasi bilan yuza", r"$S=\frac12\oint(x\,dy-y\,dx)$.<br>**1-qadam.** Ellips: $x=a\cos t$, $y=b\sin t$.<br>**2-qadam.** $x\,dy-y\,dx=ab(\cos^2t+\sin^2t)dt=ab\,dt$.<br>**3-qadam.** $S=\frac12\cdot ab\cdot2\pi=\pi ab$."),
 q2=[
  MC(r"Yarim o'qlari $a=3$, $b=2$ bo'lgan ellips yuzasi?", [r"$5\pi$", r"$6\pi$", r"$12\pi$", r"$3\pi$"], 1,
     r"$\pi ab=6\pi$.", {"val":"integrate((3*cos(t)*diff(2*sin(t),t)-2*sin(t)*diff(3*cos(t),t))/2,(t,0,2*pi))","ox":["5*pi","6*pi","12*pi","3*pi"]}),
  NUM(r"$y=x^2$ bo'ylab $(0;0)$ dan $(1;1)$ gacha $\int2xy\,dx+x^2dy$ = ?", 1, 0, r"Potensial $\varphi=x^2y$: $1\cdot1-0=1$.", {"val":"integrate(2*x*x**2+x**2*2*x,(x,0,1))"}),
 ],
 pr=P("Potensial maydonda ish", r"$\vec F=(2xy,\;x^2)$. $(0;0)$ dan $(2;1)$ gacha bajarilgan ishni toping.", [
  MC(r"1-qadam. Maydon potensialmi ($P_y=Q_x$)?", [r"Ha", r"Yo'q", r"Faqat $x>0$ da", r"Aniqlab bo'lmaydi"], 0,
     r"$P_y=2x$, $Q_x=2x$.", {"py":"diff(2*x*y,y)==diff(x**2,x)"}),
  MC(r"2-qadam. Potensial $\varphi$ = ?", [r"$xy^2$", r"$2xy$", r"$x^2y$", r"$x^2+y$"], 2,
     r"$\varphi_x=2xy$, $\varphi_y=x^2$.", {"py":"diff(x**2*y,x)==2*x*y and diff(x**2*y,y)==x**2 and diff(x*y**2,x)!=2*x*y"}),
  NUM(r"3-qadam. Ish = ?", 4, 0, r"$\varphi(2,1)-\varphi(0,0)=4$.", {"val":"(x**2*y).subs({x:2,y:1})"}),
 ])),

(2,"A13"): dict(
 ex=C("Ishlangan misol: teleskopik qator", r"$\sum_{n=1}^\infty\frac1{n(n+1)}$<br>**1-qadam.** $\frac1{n(n+1)}=\frac1n-\frac1{n+1}$.<br>**2-qadam.** $S_n=\left(1-\frac12\right)+\left(\frac12-\frac13\right)+\dots=1-\frac1{n+1}$.<br>**3-qadam.** $\lim S_n=1$."),
 q2=[
  NUM(r"$\sum_{n=1}^\infty\frac1{n(n+1)}$ = ?", 1, 0, r"$S_n=1-\frac1{n+1}\to1$.", {"val":"summation(1/(n*(n+1)),(n,1,oo))"}),
  MC(r"$\sum\frac{n}{n+1}$ — ?", [r"Yaqinlashadi", r"Uzoqlashadi", r"Yig'indisi 1", r"Yig'indisi $\frac12$"], 1,
     r"Zaruriy shart buziladi: $a_n\to1\ne0$.", {"py":"limit(n/(n+1),n,oo)==1"}),
 ],
 pr=P("Davriy o'nli kasr", r"$0{,}777\ldots=\frac7{10}+\frac7{100}+\dots$ — geometrik qator.", [
  NUM(r"1-qadam. Maxraj $q$ = ?", 0.1, 0.001, r"Har bir had oldingisidan 10 marta kichik.", {"val":"Rational(1,10)"}),
  NUM(r"2-qadam. Yig'indi (0,001 aniqlikda)?", 0.778, 0.001, r"$\frac{0{,}7}{1-0{,}1}=\frac79$.", {"val":"summation(7/10**n,(n,1,oo))"}),
  NUM(r"3-qadam. $S_3$ = ?", 0.777, 0.0005, r"$0{,}7+0{,}07+0{,}007$.", {"val":"summation(7/10**n,(n,1,3))"}),
 ])),

(2,"A14"): dict(
 ex=C("Ishlangan misol: Dalamber alomati", r"$\sum\frac{3^n}{n!}$<br>**1-qadam.** $\frac{a_{n+1}}{a_n}=\frac{3^{n+1}n!}{(n+1)!\,3^n}=\frac{3}{n+1}$.<br>**2-qadam.** $\lim\frac3{n+1}=0<1$.<br>**3-qadam.** Yaqinlashadi (yig'indisi $e^3-1$)."),
 q2=[
  MC(r"$\sum\frac{n!}{2^n}$ — ?", [r"Yaqinlashadi", r"Uzoqlashadi", r"Alomat javob bermaydi", r"Yig'indisi 2"], 1,
     r"$\frac{a_{n+1}}{a_n}=\frac{n+1}{2}\to\infty$.", {"py":"limit((factorial(n+1)/2**(n+1))/(factorial(n)/2**n),n,oo)==oo"}),
  MC(r"$\sum\frac1{n^2+1}$ — ?", [r"Uzoqlashadi", r"Yaqinlashadi", r"Alomat javob bermaydi", r"Yig'indisi 0"], 1,
     r"$\frac1{n^2+1}<\frac1{n^2}$ — taqqoslash alomati.", {"py":"summation(1/(n**2+1),(n,1,oo)).is_finite != False and N(summation(1/(n**2+1),(n,1,oo)))<2"}),
 ],
 pr=P("Dalamber alomatini qo'llash", r"$\sum_{n=1}^\infty\frac{n^2}{3^n}$ qatorini tekshiring.", [
  NUM(r"1-qadam. $\lim\frac{a_{n+1}}{a_n}$ (0,01 aniqlikda)?", 0.333, 0.01, r"$\frac{(n+1)^2}{3n^2}\to\frac13$.", {"val":"limit(((n+1)**2/3**(n+1))/(n**2/3**n),n,oo)"}),
  MC(r"2-qadam. Xulosa?", [r"Yaqinlashadi", r"Uzoqlashadi", r"Alomat javob bermaydi", r"Shartli yaqinlashadi"], 0,
     r"$L=\frac13<1$.", {"py":"limit(((n+1)**2/3**(n+1))/(n**2/3**n),n,oo)<1"}),
  NUM(r"3-qadam. Yig'indi (0,01 aniqlikda)?", 1.5, 0.01, r"$\sum n^2x^n=\frac{x(1+x)}{(1-x)^3}$, $x=\frac13$: $\frac32$.", {"val":"summation(n**2/3**n,(n,1,oo))"}),
 ])),

(2,"A15"): dict(
 ex=C("Ishlangan misol", r"$\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n!}$<br>**1-qadam.** $b_n=\frac1{n!}$ kamayadi va $\to0$ — Leybnis bajariladi.<br>**2-qadam.** Yig'indisi $1-\frac1e\approx0{,}632$.<br>**3-qadam.** 5 ta had olinsa, xato $\le\frac1{6!}\approx0{,}0014$."),
 q2=[
  NUM(r"$\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n!}$ (0,01 aniqlikda)?", 0.632, 0.01, r"$1-\frac1e$.", {"val":"summation((-1)**(n+1)/factorial(n),(n,1,oo))"}),
  MC(r"$\sum\frac{(-1)^n}{\sqrt n}$ qanday yaqinlashadi?", [r"Absolyut", r"Shartli", r"Uzoqlashadi", r"Aniqlab bo'lmaydi"], 1,
     r"Leybnis bo'yicha yaqinlashadi, $\sum\frac1{\sqrt n}$ esa uzoqlashadi ($p=\frac12$).", {"py":"integrate(1/sqrt(x),(x,1,oo))==oo and limit(1/sqrt(n),n,oo)==0 and diff(1/sqrt(x),x).subs(x,2)<0"}),
 ],
 pr=P("Kerakli aniqlik", r"$\sum\frac{(-1)^{n+1}}{n^2}$ ni 0,01 dan kichik xato bilan hisoblash uchun nechta had kerak?", [
  NUM(r"1-qadam. $\frac1{(n+1)^2}<0{,}01$ bo'lishi uchun $(n+1)^2$ qaysi sondan katta bo'lishi kerak?", 100, 0, r"$\frac1{0{,}01}=100$.", {"val":"1/Rational(1,100)"}),
  NUM(r"2-qadam. Eng kichik $n$?", 10, 0, r"$n+1>10$ → $n\ge10$.", {"py":"True","val":"10"}),
  NUM(r"3-qadam. Qatorning aniq yig'indisi $\frac{\pi^2}{12}$ (0,01 aniqlikda)?", 0.822, 0.01, r"$\frac{\pi^2}{12}\approx0{,}822$.", {"val":"summation((-1)**(n+1)/n**2,(n,1,oo))"}),
 ])),

(2,"A16"): dict(
 ex=C("Ishlangan misol: chegaralarni tekshirish", r"$\sum\frac{x^n}{n}$<br>**1-qadam.** $R=\lim\frac{n+1}{n}=1$.<br>**2-qadam.** $x=1$: $\sum\frac1n$ — uzoqlashadi. $x=-1$: Leybnis — yaqinlashadi.<br>**3-qadam.** Yaqinlashish sohasi $[-1;1)$."),
 q2=[
  MC(r"$\sum\frac{x^n}{n}$ ning yaqinlashish sohasi?", [r"$(-1;1)$", r"$[-1;1]$", r"$[-1;1)$", r"$(-1;1]$"], 2,
     r"$x=-1$ kiradi, $x=1$ kirmaydi.", {"py":"summation(1/n,(n,1,oo))==oo and summation((-1)**n/n,(n,1,oo))==-log(2)"}),
  MC(r"$\sum nx^n$ ning yaqinlashish radiusi?", [r"$1$", r"$\infty$", r"$0$", r"$\frac12$"], 0,
     r"$\frac{n}{n+1}\to1$.", {"py":"limit(n/(n+1),n,oo)==1"}),
 ],
 pr=P("Siljigan markazli qator", r"$\sum_{n=0}^\infty\frac{(x-2)^n}{3^n}$.", [
  NUM(r"1-qadam. Yaqinlashish radiusi?", 3, 0, r"$\frac{c_n}{c_{n+1}}=3$.", {"val":"limit(3**(n+1)/3**n,n,oo)"}),
  MC(r"2-qadam. Yaqinlashish oralig'i?", [r"$(-3;3)$", r"$(-1;5)$", r"$(-1;5]$", r"$(2;5)$"], 1,
     r"$|x-2|<3$. Chegaralarda $|q|=1$ — uzoqlashadi.", {"py":"summation(Integer(1)**n,(n,0,oo))==oo"}),
  NUM(r"3-qadam. $x=3$ dagi yig'indi?", 1.5, 0.001, r"$\sum\left(\frac13\right)^n=\frac32$.", {"val":"summation(Rational(1,3)**n,(n,0,oo))"}),
 ])),

(2,"A17"): dict(
 ex=C("Ishlangan misol", r"$\ln(1+x)=x-\frac{x^2}2+\frac{x^3}3-\dots$<br>**1-qadam.** $x=0{,}1$ qo'yamiz.<br>**2-qadam.** $0{,}1-0{,}005+0{,}000333=0{,}095333$.<br>**3-qadam.** Aniq: $\ln1{,}1=0{,}0953102\dots$ Xato $<\frac{0{,}1^4}{4}=0{,}000025$."),
 q2=[
  MC(r"$\cos x$ Makloren qatori?", [r"$x-\frac{x^3}6+\dots$", r"$1-\frac{x^2}2+\frac{x^4}{24}-\dots$", r"$1+\frac{x^2}2+\frac{x^4}{24}+\dots$", r"$1-x+\frac{x^2}2-\dots$"], 1,
     r"Faqat juft darajalar, ishoralar navbatlashadi.", {"val":"series(cos(x),x,0,5).removeO()","ox":["x-x**3/6","1-x**2/2+x**4/24","1+x**2/2+x**4/24","1-x+x**2/2"],"sym":1}),
  NUM(r"23 kishilik guruhda kamida ikkitasining tug'ilgan kuni bir xil bo'lish ehtimoli (aniq formula, 0,01 aniqlikda)?", 0.507, 0.01,
     r"$1-\prod_{k=1}^{22}\left(1-\frac{k}{365}\right)\approx0{,}507$.", {"val":"1-Mul(*[1-Rational(k,365) for k in range(1,23)])"}),
 ],
 pr=P("32 bitli xesh to'qnashuvi", r"CRC32 kabi 32 bitli nazorat yig'indisida $N=2^{32}$ ta qiymat bor. Tug'ilgan kun formulasidan foydalanamiz.", [
  NUM(r"1-qadam. $\sqrt N=\sqrt{2^{32}}$ = ?", 65536, 0, r"$2^{16}=65536$.", {"val":"sqrt(2**32)"}),
  NUM(r"2-qadam. 50% to'qnashuv uchun urinishlar soni $\approx1{,}1774\sqrt N$ (yuzlikkacha)?", 77163, 100, r"$1{,}1774\cdot65536\approx77\,163$. Atigi 77 mingta urinish!", {"val":"sqrt(2*log(2))*2**16"}),
  NUM(r"3-qadam. $n=10\,000$ urinishda to'qnashuv ehtimoli $1-e^{-\frac{n(n-1)}{2N}}$ (0,001 aniqlikda)?", 0.0116, 0.001, r"$\frac{10^4\cdot9999}{2\cdot2^{32}}\approx0{,}01164$, ehtimol $\approx0{,}0116$.", {"val":"1-exp(-Rational(10000*9999,2*2**32))"}),
 ])),

(2,"A18"): dict(
 ex=C("Ishlangan misol", r"$f(x)=x$, $(-\pi;\pi)$<br>**1-qadam.** Toq funksiya → $a_n=0$.<br>**2-qadam.** $b_n=\frac1\pi\int_{-\pi}^{\pi}x\sin nx\,dx=\frac{2(-1)^{n+1}}{n}$.<br>**3-qadam.** $x=2\left(\sin x-\frac{\sin2x}{2}+\frac{\sin3x}{3}-\dots\right)$."),
 q2=[
  MC(r"$f(x)=x$ uchun $b_2$ = ?", [r"$1$", r"$-1$", r"$2$", r"$0$"], 1,
     r"$\frac{2(-1)^{3}}{2}=-1$.", {"val":"integrate(x*sin(2*x),(x,-pi,pi))/pi","ox":["1","-1","2","0"]}),
  MC(r"$f(x)=|x|$ (juft funksiya) qatorida qaysi hadlar bor?", [r"Faqat sinuslar", r"Faqat kosinuslar (va $a_0$)", r"Ikkalasi", r"Faqat $a_0$"], 1,
     r"Juft funksiya × $\sin nx$ (toq) = toq → $b_n=0$.", {"py":"integrate(Abs(x)*sin(x),(x,-pi,pi))==0 and integrate(Abs(x)*cos(x),(x,-pi,pi))!=0"}),
 ],
 pr=P("Davriy signal (beaconing)", r"Zararli dastur har 60 sekundda serverga bog'lanadi. Trafik signalini Furye tahlili bilan tekshiramiz.", [
  NUM(r"1-qadam. Asosiy chastota $f=\frac1T$ (Hz, 0,001 aniqlikda)?", 0.0167, 0.001, r"$\frac1{60}\approx0{,}0167$ Hz. Spektrda shu chastotada keskin cho'qqi chiqadi.", {"val":"Rational(1,60)"}),
  NUM(r"2-qadam. To'rtburchak to'lqinda 3-garmonika amplitudasi 1-garmonikaning qancha qismi (0,01 aniqlikda)?", 0.333, 0.01, r"$\frac{4}{3\pi}:\frac4\pi=\frac13$.", {"val":"Rational(1,3)"}),
  NUM(r"3-qadam. $f(x)=x$ qatori $x=\frac\pi2$ da nimaga yaqinlashadi (0,01 aniqlikda)?", 1.571, 0.01, r"$f\left(\frac\pi2\right)=\frac\pi2$. Shundan Leybnis qatori chiqadi: $1-\frac13+\frac15-\dots=\frac\pi4$.", {"val":"2*summation((-1)**n/(2*n+1),(n,0,oo))"}),
 ])),
}
