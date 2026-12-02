# Cuestionario para el examen 4 de métodos numéricos aplicados a la ingeniería civil

NOTA: Este cuestionario es un resumen de los temas que se abordarán en el examen 4. Algunas de las preguntas formuladas en este cuestionario no se estudiaron en clase, por lo que se recomienda investigar y estudiar por cuenta propia dichos temas.

Libros recomendados:
* Chapra, S. C. & Canale, R. P. (2021). Numerical Methods for Engineers (8th ed.). McGraw-Hill.
* Burden, R. L., Faires, J. D., & Burden, A. M. (2011). *[Numerical analysis](https://faculty.ksu.edu.sa/sites/default/files/numerical_analysis_9th.pdf)* (9th ed.). Cengage Learning.
* Burden, R. L., Faires, J. D., & Burden, A. M. (2016). *[Numerical analysis](http://ir.harambeeuniversity.edu.et/handle/123456789/1576)* (10th ed.). Cengage Learning.


## Integración con Gauss-Legendre
1. Explique la idea de la cuadratura gaussiana: ¿qué se elige de forma óptima (nodos y pesos) y qué ventaja ofrece frente a Newton-Cotes con puntos equiespaciados? ¿Para qué tipo de integrandos es adecuada?
1. ¿Por qué una cuadratura de $n$ puntos puede integrar exactamente polinomios hasta grado $2n-1$ ($n$ nodos + $n$ pesos = $2n$ parámetros, frente a los $2n$ coeficientes de un polinomio de grado $2n-1$)?
1. Para $n=2$ en $[-1,1]$, plantee el sistema $c_1+c_2=2$, $c_1x_1+c_2x_2=0$, $c_1x_1^2+c_2x_2^2=2/3$, $c_1x_1^3+c_2x_2^3=0$ y demuestre que la solución única (salvo permutación) es $c_1=c_2=1$, $x_1=-\sqrt3/3$, $x_2=\sqrt3/3$.
1. Use la recursión de Bonnet, $P_0=1$, $P_1=\xi$, $P_n=\frac{(2n-1)\xi P_{n-1}-(n-1)P_{n-2}}{n}$, para obtener $P_2$ y $P_3$. Calcule sus raíces y compruebe que coinciden con los nodos de $n=2$ y $n=3$.
1. Con la fórmula de los pesos $w_i=\frac{2}{(1-\xi_i^2)\,[P_n'(\xi_i)]^2}$, verifique que para $n=2$ se obtiene $w_1=w_2=1$.
1. Deduzca el cambio de variable $x=\frac{(b-a)\xi+(a+b)}{2}$ y demuestre que $\int_a^b f(x)\,dx=\frac{b-a}{2}\int_{-1}^{1}f\!\left(\frac{(b-a)\xi+a+b}{2}\right)d\xi\approx\frac{b-a}{2}\sum w_if\!\left(\frac{(b-a)\xi_i+a+b}{2}\right)$.
1. Aplique la cuadratura de Gauss-Legendre con $n=3$ a $\int_0^\pi\sin x\,dx$. Calcule el error relativo.
1. Compare las formas en Python para obtener nodos y pesos: `sympy.integrals.quadrature.gauss_legendre`, `numpy.polynomial.legendre.leggauss` y `scipy.special.roots_legendre`.
1. Explique el uso de la función de Python `scipy.integrate.fixed_quad`.


## Integrales impropias
1. Para integrar numéricamente integrales impropias se deben realizar cambios de variables para transformar la integral a una propia. Explique al menos tres cambios de variable que permitan hacer esta conversión. Indique las condiciones para los cuales dichos cambios de variables son válidos.

## Quadpack
Indique como se usan las siguientes funciones de Python. Ilustre su uso con ejemplos pequeños:
1. `scipy.integrate.quad`
1. `scipy.integrate.dblquad`
1. `scipy.integrate.tplquad`
1. `scipy.integrate.nquad`

## Preguntas varias
Para cada integrando proponga el método más adecuado y justifique: 
1. Una función periódica sobre un periodo completo.
1. Una gaussiana estrecha.
1. Una integral con singularidad en un extremo.
1. Datos tabulados con espaciado desigual.
1. Un polinomio de grado 9.

---

## Repaso de variables aleatorias y distribuciones de probabilidad 
Las preguntas de esta seccion tienen 3x más probabilidad de aparecer en el examen que las otras preguntas.

1. Defina matemáticamente qué es un espacio muestral y qué es una medida de probabilidad. ¿Qué propiedades debe cumplir una medida de probabilidad? ¿Qué es una variable aleatoria.
1. ¿Que es una función de distribución acumulada (CDF). ¿Qué propiedades debe cumplir la CDF?
1. ¿Qué es una función de densidad de probabilidad (PDF) y cómo se relaciona con la CDF? ¿Qué propiedades debe cumplir la PDF?
1. Defina qué es una función de distribución de probabilidad discreta (PMF) y cómo se relaciona con la CDF. ¿Qué propiedades debe cumplir la PMF?
1. Defina qué es una función de distribución de probabilidad multivariada y cómo se relaciona con la CDF. ¿Qué propiedades debe cumplir la función de densidad multivariada?
1. Defina que es la esperanza matemática de una variable aleatoria y cómo se calcula para variables discretas y continuas. ¿Qué propiedades debe cumplir la esperanza matemática?
1. Defina que es la varianza de una variable aleatoria y cómo se calcula para variables discretas y continuas. ¿Qué propiedades debe cumplir la varianza? 
1. ¿Qué es la varianza muestral? ¿Por qué en la estimación de la varianza muestral se divide por $N-1$ en lugar de $N$?
1. ¿Qué son las variables aleatorias independientes? Qué propiedades cumplen las variables aleatorias independientes? Como son las distribuciones de probabilidad de variables aleatorias independientes?
1. Explique la función de distribucion normal y sus propiedades. ¿Qué es la función de distribución normal multivariada y cuáles son sus propiedades?
1. Explique la función de distribución exponencial y sus propiedades.
1. Explique la función de distribución uniforme y sus propiedades.
1. Explique la función de distribución de Poisson y sus propiedades.

## Números aleatorios verdaderos y entropía

1. Defina qué es un número aleatorio verdadero y mencione cuatro fuentes físicas de las que pueden provenir. 
1. ¿Qué es la "entropía" en computación en el contexto de la generación de números aleatorios? Mencione al menos cinco fuentes de entropía que puede recolectar un sistema operativo.

## Generadores pseudoaleatorios: semilla y periodo

1. Defina generador pseudoaleatorio y semilla. ¿Qué ocurre si dos ejecuciones de un programa usan exactamente la misma semilla? Explique las ventajas y los riesgos de esa propiedad.
1. ¿Por qué todo PRNG implementado en un computador tiene necesariamente un periodo finito? Defina periodo.
1. ¿Qué significa que las propiedades estadísticas de un PRNG de alta calidad sean "virtualmente indistinguibles" de las de una secuencia verdaderamente aleatoria? ¿Implica eso que sea impredecible? Justifique.
1. ¿Qué propiedades deseables debe cumplir un PRNG? Mencione al menos cinco propiedades.
1. Qué es un test estadístico para PRNG y qué es una batería de tests. Mencione al menos tres baterías de tests ampliamente usadas y explique brevemente cómo funcionan.

## Generadores criptográficamente seguros (CSPRNG)
1. Defina CSPRNG y explique en qué se diferencia de un PRNG estándar. Mencione cinco aplicaciones donde se requiere un CSPRNG. ¿Qué módulo estándar de Python debería usarse para su generaion y de dónde obtiene su aleatoriedad?
1. Con respecto a la seguridad informática, ¿por qué es importante que un CSPRNG sea resistente a ataques de predicción? Un atacante conoce el algoritmo de un generador y observa muchas salidas consecutivas. ¿Qué propiedad deben cumplir los CSPRNG en esa situación y por qué un generador como MT19937 no la cumple?
1. Menciona al menos tres CSPRNG ampliamente usados y explique brevemente cómo funcionan.

## Generador congruencial lineal (LCG) y RANDU
1. ¿Explique en detalle la matemática detrás de un generador congruencial lineal (LCG)? Escriba su recurrencia y explique cada parámetro ($m$, $a$, $c$, $X_0$) junto con sus restricciones. 
1. Con $m=16$, $a=5$, $c=3$ y $X_0=7$, calcule $X_1,\dots,X_5$ y los respectivos $U_i=X_i/m$.
1. Haga un programa de Python que genere $n$ valores de un LCG con parámetros $m=2^{32}$, $a=1664525$, $c=1013904223$ y semilla $X_0=12345$.
1. Indique los parámetros del generador RANDU y qué defecto se observa al graficar tres valores consecutivos $(U_n,U_{n+1},U_{n+2})$.
1. ¿Cuál es la crítica principal a los LCG con respecto a los planos hiperdimensionales? ¿Qué se puede hacer para mejorar la calidad de un LCG? ¿Qué sucede en particular con el generador RANDU?
1. Mencione las ventajas y desventajas de un LCG. ¿Por qué no es apto para criptografía?

## Mersenne Twister, Xoshiro, PCG y bibliotecas
1. Explique el algoritmo MT19937: autores, año, periodo, y resultados frente a las baterías Diehard y TestU01. ¿Qué problema presentan dos instancias de MT19937 inicializadas con estados casi idénticos? ¿Qué implicación tiene para elegir semillas en cómputo paralelo? Enumere en qué lenguajes/herramientas MT19937 es (o fue) el generador por defecto y hasta cuándo.
1. Explique el algoritmo Xoshiro256++: autores, año, periodo, capacidad de «salto» y en qué lenguaje es el generador por defecto. ¿Por qué es útil la capacidad de salto en cómputo paralelo?
1. Explique el algoritmo PCG64: autores, año, periodo, número de flujos independientes, función de avance y papel como generador por defecto.
1. ¿Cuáles son los generadores pseudoaleatorios por defecto en Python, NumPy, SciPy, MATLAB y EXCEL? ¿Qué generador se usa en `random` y cuál en `numpy.random`? ¿Qué generador se usa en `scipy.stats` para generar muestras aleatorias de distribuciones de probabilidad?

## Muestreo de variables aleatorias
1. Explique la idea de muestreo de variables aleatorias y cómo se relaciona con la generación de números aleatorios. ¿Qué es un generador de variables aleatorias y cómo se relaciona con un generador de números aleatorios? ¿Qué es un generador de variables aleatorias de propósito general y cómo se relaciona con un generador de variables aleatorias específico?
1. Enumere los métodos principales para generar muestras de variables aleatorias y explique brevemente cómo funcionan. ¿Qué método es más eficiente para distribuciones continuas y cuál para distribuciones discretas?

## Muestreo por transformada inversa 
1. Defina la función inversa generalizada (función cuantil) $F_X^{-1}(u)=\inf\{x\in\mathbb{R}:u\le F_X(x)\}$. ¿Por qué es necesaria si $F_X$ no es invertible en general? Interprete qué ocurre con valores de $u$ dentro de un salto de $F_X$. ¿Qué es el operador matemático $\inf$ y cuál es su diferencia con $\min$?
1. Enuncie el teorema del muestreo por transformada inversa.
1. Demuestre el teorema: si $U\sim\text{Unif}[0,1]$, entonces $F_X^{-1}(U)$ tiene CDF $F_X$. Use la equivalencia $F_X^{-1}(u)\le x\iff u\le F_X(x)$. Esta demostración se encuentra en [Wikipedia](https://en.wikipedia.org/wiki/Inverse_transform_sampling), seccion `Proof of correctness` (vale por 5 preguntas).

---

1. Deduzca el generador de variables exponenciales de parámetro $\lambda$ por transformada inversa. Justifique por qué se puede usar $-\ln(U)/\lambda$ en lugar de $-\ln(1-U)/\lambda$.
1. En el código [inverse_transform_sampling.py](***) se usa `rng.uniform(realmin, 1.0, n)`. ¿Por qué se evita $u=0$ y qué es `realmin`?
1. Enumere tres ventajas del muestreo por transformada inversa. Enumere tres inconvenientes del método y explique por qué la extensión multivariada se vuelve intratable.

## Método de aceptación-rechazo
1. Describa el algoritmo de aceptación-rechazo.
1. Demuestre matemáticamente que este algoritmo genera muestras con CDF $F_X$. Se encuentra en [Wikipedia](https://en.wikipedia.org/wiki/Rejection_sampling), seccion Theory (vale por 5 preguntas). 
  * *Paso A.* Calcule la probabilidad total de aceptación $P(\text{Aceptado})$ (con $f$ densidad no normalizada y $f\le Mg$).
  * Paso B.* Calcule la probabilidad conjunta $P(X\le x\text{ y Aceptado})$.
  * Paso C.* Combine A y B para demostrar que las muestras aceptadas tienen CDF $F_X$.
  * Demuestre que el número medio de propuestas por muestra aceptada es $M/\int f(y)\,dy$.

---

1. Enumere cuatro ventajas del método acepta-rechazo.  Enumere cuatro inconvenientes del método.

## Muestras gaussianas, Box-Muller, Ziggurat y SciPy

1. ¿Qué métodos se pueden emplear para generar muestras de una distribución normal $\mathcal{N}(\mu,\sigma^2)$?
1. Detalle el método de Box-Muller y explique cómo se obtiene una muestra de $\mathcal{N}(\mu,\sigma^2)$ a partir de las salidas de Box-Muller.
1. Demuestre matemáticamente que el método de Box-Muller genera dos normales estándar independientes a partir de dos uniformes independientes. Esta demostracion se puede encontrar [aquí](https://math.nyu.edu/~goodman/teaching/MonteCarlo2005/notes/GaussianSampling.pdf) (vale por 5 preguntas)
    * Paso A. Escriba las ecuaciones de Box-Muller para obtener $Z_1,Z_2$ a partir de $U_1,U_2\sim\text{Unif}(0,1)$.
    * Paso B. Muestre que el par $(Z_1,Z_2)$ de normales estándar independientes tiene densidad conjunta con simetría circular.
    * Paso C. Pase a coordenadas polares y demuestre que $R$ y $\Theta$ son independientes y que $\Theta\sim\text{Unif}[0,2\pi]$.
    * Paso D. Demuestre que $S=R^2$ sigue una distribución exponencial con media 2 ($\chi^2$ con 2 grados de libertad) y que $F_S(s)=1-e^{-s/2}$.
    * Paso E. Use la transformada inversa para obtener $R=\sqrt{-2\ln U_1}$ y complete la deducción de las ecuaciones de Box-Muller.
    * Paso F. A partir de las ecuaciones de Box-Muller, demuestre que $E[Z_1]=0$ y $E[Z_1^2]=1$.

---

1. En `box_muller.py` explique el propósito de `n_pairs=(n+1)//2`, de `np.clip(..., a_min=np.finfo(float).tiny)`, de `np.concatenate` y de `Z[:n]`.
1. ¿Cómo se obtiene una muestra de $\mathcal{N}(\mu,\sigma^2)$ a partir de las salidas de Box-Muller?
1. Compare Box-Muller con la transformada inversa directa para la normal. ¿Qué dificultad de esta última evita?
1. Explique la idea del método de Ziggurat para generar muestras de una distribución normal. ¿Qué ventaja tiene frente a Box-Muller y la transformada inversa directa?
1. Explique como se usa `scipy.stats` para la generación de muestras de variables aleatorias, calcular la CDF, la PDF y la función cuantil. Calcular la media y la varianza de una distribución. Ilustre con ejemplos pequeños.

## Simulación de Monte Carlo y estimación de integrales

FALTA


<!---
### 1. Programming questions

You will be asked several questions related to computer programming, including topics in **Python**, **NumPy**, and **SciPy**. Carefully review and understand all codes discussed during the course.

---

### 2. Mathematical optimization basics

* Describe the goal of mathematical optimization. Identify the different components of optimization: objective function, inequality and equality constraints, design variables, bounds, feasible region ($\mathcal{D}$), etc.
* Explain how a maximization problem can be transformed into a minimization problem. Provide the mathematical expression for this transformation.
* What is the mathematical definition of a local and a global minimum?
* What is a convex optimization problem? What characteristic of convex problems simplifies the search for an optimum? What is the implication for non-convex problems?
* What is the gradient? What is the Hessian matrix? How can its definiteness at a critical point (where the gradient is zero) be used to classify that point as a local minimum, maximum, or saddle point? Define the conditions for optimality in terms of the gradient and the Hessian matrix.
* Explain univariate and multivariate Taylor's series expansion. What is the associated formula? 

---

### 3. Univariate optimization

* What is the problem statement for univariate optimization? What are the assumptions on the problem?
* Why is it important to perform bracketing before carrying out unidimensional optimization? Provide two conditions that define a bracketed minimum.
* How to set the tolerance for univariate optimization methods?
* What are the main criteria for choosing one optimization method over another?

---

### 4. Multivariate optimization

* Explain a the forms of a quadratic equation $f(\boldsymbol{x}) = \frac{1}{2}\boldsymbol{x}^T\boldsymbol{A}\boldsymbol{x} + \boldsymbol{b}^T\boldsymbol{x} + c$ based on the characteristics of matrix $\boldsymbol{A}$
* What two components must be determined at each iteration of a gradient descent method? 
* What is the step size $\eta$ in a gradient descent method?
* Describe the primary drawback of the steepest descent method when optimizing functions with narrow, elongated valleys.
* Define line minimization or line search.
* Show that in the context of line search $\phi'(\eta) = \boldsymbol{g}_{k+1} \cdot \boldsymbol{d}_k$.
* Show that the general condition for feasible descent directions $f(\boldsymbol{x}_{k+1}) < f(\boldsymbol{x}_k)$ holds when, in the context of line search, $\phi'(0) = \boldsymbol{g}_k \cdot \boldsymbol{d}_k < 0$.
* What is a deflected gradient method?
* Discuss the different rates of convergence in optimization: linear convergence, superlinear convergence, quadratic convergence.
* Discuss the different stopping criteria for gradient descent methods.
* Show that in the context of steepest descent with line search $\phi'(\eta^*) = \boldsymbol{g}_{k+1} \cdot \boldsymbol{g}_k = 0$. How can we interpret this result from a geometrical point of view?

---

### 5. Optimization methods

For each of the following optimization techniques, explain:

* Advantages
* Disadvantages
* Main features
* Selection criteria
* Python implementation (API or usage)
* Mathematical derivation (if covered in class)

**Optimization methods:**

* Univariate optimization:
  * Golden section search
  * Parabolic interpolation
  * Newton's method
  * Brent's method
  * Line search
  
* Multivariate unconstrained optimization:
  * Gradient descent
  * Steepest descent
  * Newton's method (with and without adaptive step length)
  * Marquardt's method (what is the role of the damping parameter $\lambda_k$?)
  * Trust-region methods
  * Quasi-Newton methods
  * Conjugated gradient

  * Line search:
    * Exact vs. inexact line search methods
    * Inexact line search methods:
      * Goldstein test
      * Wolfe conditions
      * Armujo's rule

--->