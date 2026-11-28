# Іспанська версія, порція 2: хаби «Fuerza» і «Entrenar en casa» та їхні 8 статей. Доповнює словники з blog_es.py.
from blog_es import HUB_ES, POSTS_ES

HUB_ES["strength"] = {
 "nav": "Fuerza",
 "title": "Entrenamiento de fuerza: diario de entrenos, progresión, 1RM, descansos | Tonn",
 "desc": "Guías prácticas para entrenar en el gimnasio: llevar un diario de entrenamiento, sobrecarga progresiva, estimar tu 1RM y descansar entre series.",
 "h1": "Entrenamiento de fuerza: todas las guías",
 "intro": ["La fuerza constante nace de registrar lo que haces y de exigir un poco más a tus músculos con el tiempo. Estas guías cubren los fundamentos del entrenamiento en el gimnasio: cómo llevar un diario, cómo progresar sin estancarte, cómo estimar tu repetición máxima y cuánto descansar.",
           "La técnica va siempre antes que el peso. Si tienes dudas sobre un ejercicio, pregunta a un entrenador cualificado y usa un compañero que te asegure o barras de seguridad en las series pesadas."],
 "groups": ["Fundamentos del gimnasio y progreso"],
 "app_h": "Un diario de gimnasio en tu bolsillo",
 "app_p": "TonnPower está en desarrollo. Es un diario de gimnasio sin conexión que registra el peso y las repeticiones de cada serie, rellena el peso anterior, tiene un temporizador de descanso con cuenta atrás por voz y muestra tus récords personales.",
}

HUB_ES["home-workouts"] = {
 "nav": "Entrenar en casa",
 "title": "Entrenar en casa: planes con peso corporal, plancha y hábitos diarios | Tonn",
 "desc": "Guías prácticas para entrenar en casa sin material: un plan de 30 días, flexiones y sentadillas, la plancha y cómo crear un hábito diario de ejercicio.",
 "h1": "Entrenar en casa: todas las guías",
 "intro": ["No necesitas un gimnasio para ponerte en forma. Unos pocos ejercicios con tu propio peso, hechos con regularidad, pueden desarrollar fuerza y resistencia. Estas guías te dan un plan de 30 días, objetivos diarios de repeticiones, la plancha y una forma de convertir el ejercicio en hábito.",
           "Empieza poco a poco, mantén una buena técnica y aumenta de forma gradual. Los días de descanso forman parte del plan."],
 "groups": ["Empieza a entrenar en casa", "Core y constancia"],
 "app_h": "Entrenar en casa con una app",
 "app_p": "TonnFit y TonnAIM están en desarrollo. TonnFit abarca entrenamientos con tu peso corporal y con material, con programas de 30 días y un seguimiento; TonnAIM está pensado para ejercicios diarios con un botón «+5», rachas de días y planchas.",
}

POSTS_ES["workout-diary-why-and-how"] = {
 "title": "Cómo llevar un diario de entrenamiento y por qué compensa",
 "desc": "Por qué conviene llevar un diario de entrenamiento, qué anotar y cómo usarlo para progresar de forma constante en el gimnasio.",
 "body": """
<p>La memoria es un mal entrenador. Sin notas es fácil repetir los mismos pesos durante meses u olvidar lo que funcionó. Un diario de entrenamiento convierte el entrenamiento en un proceso medible.</p>
<h2>Por qué llevar uno</h2>
<ul>
<li>Ves un progreso real, incluso cuando el espejo todavía no lo muestra.</li>
<li>Sabes qué levantar hoy porque la semana pasada está anotada.</li>
<li>Revela patrones: qué ejercicios se estancan y cuándo te recuperas mejor.</li>
<li>Te mantiene constante porque cada sesión es un pequeño récord que superar.</li>
</ul>
<h2>Qué anotar</h2>
<ul>
<li>La fecha y los ejercicios.</li>
<li>El peso y las repeticiones de cada serie.</li>
<li>El tiempo de descanso entre series, si lo controlas.</li>
<li>Una nota breve sobre cómo te sentiste: energía, sueño, agujetas.</li>
</ul>
[[p_bench.jpg|Press de banca con barra, un ejercicio clásico para registrar]]
<h2>Cómo usar las notas</h2>
<ol>
<li>Antes de una sesión, mira las cifras de la última vez.</li>
<li>Intenta superarlas con una repetición más o un pequeño aumento de peso.</li>
<li>Cada pocas semanas revisa el registro y ajusta el plan.</li>
</ol>
<h2>¿Papel o app?</h2>
<p>Sirven ambos si lo usas todas las veces. Una app ahorra tiempo porque puede rellenar el peso de la sesión anterior y mostrar gráficos automáticamente.</p>
<p>Nuestra app TonnPower, en desarrollo, es un diario de gimnasio: registra el peso y las repeticiones de cada serie, rellena el peso anterior, tiene un temporizador de descanso con cuenta atrás por voz y muestra tus récords personales.</p>
""",
}

POSTS_ES["progressive-overload-explained"] = {
 "title": "Sobrecarga progresiva: cómo ganar fuerza sin estancarte",
 "desc": "Qué es la sobrecarga progresiva, cinco formas prácticas de aplicarla y cómo evitar estancarte en el entrenamiento de fuerza.",
 "body": """
<p>El cuerpo se adapta a las exigencias que se le plantean. Si levantas el mismo peso con las mismas repeticiones para siempre, no tiene motivo para cambiar. La sobrecarga progresiva significa simplemente pedir poco a poco un poco más a tus músculos con el tiempo.</p>
<h2>Cinco formas de progresar</h2>
<ol>
<li><strong>Añadir peso.</strong> Un pequeño aumento, como 1–2,5 kg en ejercicios de tren superior o 2,5–5 kg en los de tren inferior, cuando puedes completar todas las repeticiones previstas con buena técnica.</li>
<li><strong>Añadir repeticiones.</strong> Mantén el mismo peso y busca una repetición más por serie.</li>
<li><strong>Añadir series.</strong> Una serie extra aumenta el volumen.</li>
<li><strong>Mejorar la técnica.</strong> Un rango de movimiento más profundo o un tempo más lento es una forma legítima de progreso.</li>
<li><strong>Acortar el descanso.</strong> Hacer el mismo trabajo en menos tiempo.</li>
</ol>
[[p_deadlift.jpg|El peso muerto, un ejercicio básico en el que los pequeños aumentos se acumulan]]
<h2>Una regla sencilla</h2>
<p>Elige un rango de repeticiones, por ejemplo 3 series de 8–12. Cuando llegues a 12 repeticiones en todas las series con buena técnica, aumenta el peso y vuelve hacia las 8.</p>
<h2>Cuando el progreso se detiene</h2>
<ul>
<li>Revisa el sueño, la proteína y la ingesta total de comida.</li>
<li>Haz una semana más suave (descarga) cada 6–8 semanas.</li>
<li>Cambia una sola variable cada vez.</li>
<li>Asegúrate de anotar de verdad las cifras.</li>
</ul>
<h2>Seguridad</h2>
<p>Nunca sacrifiques la técnica por el peso y consulta a un entrenador cualificado si tienes dudas sobre un ejercicio. La app TonnPower, en desarrollo, guardará tus pesos y repeticiones para que siempre sepas qué superar la próxima vez.</p>
""",
}

POSTS_ES["one-rep-max-1rm-calculate"] = {
 "title": "Qué es el 1RM y cómo estimarlo con seguridad",
 "desc": "Qué es la repetición máxima (1RM), cómo estimarla con la fórmula de Epley y cómo usarla para planificar tu entrenamiento.",
 "body": """
<p>La repetición máxima, o 1RM, es el peso más alto que puedes levantar una vez con buena técnica. Es una referencia útil para planificar los pesos de entrenamiento, pero medirla directamente es duro para el cuerpo y arriesgado sin alguien que te asegure.</p>
<h2>Estímala en su lugar</h2>
<p>Puedes estimar el 1RM a partir de una serie más ligera hecha cerca del fallo con la fórmula de Epley:</p>
<p><strong>1RM ≈ peso × (1 + repeticiones ÷ 30)</strong></p>
<p>Ejemplo: levantas 60 kg durante 8 repeticiones. 60 × (1 + 8 ÷ 30) ≈ 76 kg. Trata el resultado como una estimación aproximada, porque la fórmula es menos precisa por encima de unas 10 repeticiones.</p>
[[p_squat.jpg|La sentadilla con barra, un ejercicio que suele seguirse con un 1RM estimado]]
<h2>Cómo usarlo</h2>
<ul>
<li><strong>Fuerza:</strong> entrena aproximadamente al 80–90 % del 1RM con pocas repeticiones.</li>
<li><strong>Crecimiento muscular:</strong> alrededor del 65–80 % con repeticiones moderadas (6–12).</li>
<li><strong>Resistencia:</strong> cargas más ligeras con más repeticiones.</li>
</ul>
<p>Estos rangos son pautas generales y la respuesta individual varía.</p>
<h2>Seguridad</h2>
<ul>
<li>Calienta a fondo.</li>
<li>Usa un compañero que te asegure o barras de seguridad en sentadillas y press de banca pesados.</li>
<li>No pruebes un máximo real cuando estés cansado o solo.</li>
</ul>
<h2>Síguelo con el tiempo</h2>
<p>El número importa menos que su tendencia. Si tu 1RM estimado sube a lo largo de las semanas, tu programa funciona. La app TonnPower, en desarrollo, muestra un 1RM estimado con la fórmula de Epley junto a tus récords personales.</p>
""",
}

POSTS_ES["how-long-rest-between-sets"] = {
 "title": "¿Cuánto debes descansar entre series?",
 "desc": "Cuánto descansar entre series según tu objetivo: fuerza, crecimiento muscular o resistencia, con consejos prácticos.",
 "body": """
<p>El descanso entre series afecta a cuánto podrás levantar en la siguiente. Si descansas muy poco, el rendimiento cae; si descansas demasiado, la sesión se alarga. La cantidad adecuada depende de tu objetivo y del ejercicio.</p>
<h2>Pautas generales</h2>
<ul>
<li><strong>Fuerza (pesado, 1–5 repeticiones):</strong> 2–5 minutos, para poder levantar pesado otra vez.</li>
<li><strong>Crecimiento muscular (6–12 repeticiones):</strong> 1–3 minutos. Más para los grandes ejercicios compuestos como las sentadillas, menos para los de aislamiento como los curls.</li>
<li><strong>Resistencia (15+ repeticiones):</strong> 30–90 segundos.</li>
</ul>
[[p_row.jpg|Remo inclinado con barra, un ejercicio compuesto que suele necesitar más descanso]]
<h2>Factores que cambian la respuesta</h2>
<ul>
<li><strong>Tamaño del ejercicio:</strong> los ejercicios multiarticulares cansan más que los monoarticulares.</li>
<li><strong>Nivel de forma física:</strong> los principiantes suelen recuperarse antes porque levantan menos.</li>
<li><strong>Tiempo disponible:</strong> puedes usar superseries para ahorrar tiempo.</li>
</ul>
<h2>Usa un temporizador</h2>
<p>Es fácil desplazarse por el teléfono y dejar que un descanso de un minuto se convierta en cinco. Un temporizador mantiene el descanso constante para que puedas comparar sesiones. Cuando suene, empieza la siguiente serie.</p>
<h2>Señales de que necesitas más descanso</h2>
<ul>
<li>Las repeticiones caen bruscamente entre series.</li>
<li>Tu técnica se deshace.</li>
<li>Sigues respirando con dificultad cuando empieza la siguiente serie.</li>
</ul>
<p>La app TonnPower, en desarrollo, tiene un temporizador de descanso con cuenta atrás por voz, para que no tengas que mirar el teléfono.</p>
""",
}

POSTS_ES["home-workout-no-equipment-30-days"] = {
 "title": "Entrenamiento en casa sin material: un plan de 30 días",
 "desc": "Un plan sencillo de 30 días con peso corporal para hacer en casa sin material: ejercicios, estructura semanal y consejos para ser constante.",
 "body": """
<p>No necesitas un gimnasio para ponerte en forma. Un puñado de ejercicios con tu propio peso, hechos con regularidad, pueden desarrollar fuerza y resistencia. Aquí tienes un plan directo de 30 días.</p>
<h2>Ejercicios básicos</h2>
<p><strong>Sentadillas</strong> para piernas y glúteos.</p>
[[m_squat.jpg|Sentadillas]]
<p><strong>Flexiones</strong> para pecho, hombros y brazos. Hazlas de rodillas si lo necesitas.</p>
[[m_pushup.jpg|Flexiones]]
<p><strong>Zancadas</strong> para el equilibrio y la fuerza de piernas.</p>
[[m_lunge.jpg|Zancadas alternas]]
<p><strong>Puente de glúteos</strong> para la parte posterior de la cadera y el core.</p>
[[m_glute.jpg|Puente de glúteos]]
<h2>La estructura semanal</h2>
<ul>
<li><strong>Días 1, 3, 5:</strong> entrenamiento (20–30 minutos). Circuito de los cuatro ejercicios más una plancha.</li>
<li><strong>Días 2, 4:</strong> paseo o estiramientos.</li>
<li><strong>Días 6–7:</strong> descanso o una actividad suave que disfrutes.</li>
</ul>
<h2>Progresión durante 30 días</h2>
<ul>
<li><strong>Semana 1:</strong> 2 rondas de 8–10 repeticiones de cada ejercicio.</li>
<li><strong>Semana 2:</strong> 3 rondas de lo mismo.</li>
<li><strong>Semana 3:</strong> añade 2–3 repeticiones o ralentiza el tempo.</li>
<li><strong>Semana 4:</strong> usa variantes más difíciles, como una sentadilla más profunda o flexiones completas.</li>
</ul>
<h2>Consejos</h2>
<ul>
<li>Calienta de 3 a 5 minutos y enfría con un estiramiento.</li>
<li>Prioriza la buena técnica sobre la velocidad.</li>
<li>Usa un temporizador o una app que registre tus entrenamientos.</li>
</ul>
<p>Nuestra app TonnFit, en desarrollo, abarca entrenamientos con peso corporal y con material, con programas de 30 días y un seguimiento.</p>
""",
}

POSTS_ES["how-many-push-ups-and-squats-per-day"] = {
 "title": "¿Cuántas flexiones y sentadillas debe hacer un principiante al día?",
 "desc": "Cuántas flexiones y sentadillas debe hacer un principiante a diario, cómo empezar, progresar con seguridad y cuándo descansar.",
 "body": """
<p>No hay una cifra universal, porque la cantidad adecuada depende de tu forma física y tu recuperación. Lo que importa es empezar en un nivel que puedas repetir con buena técnica y aumentarlo poco a poco.</p>
<h2>Encuentra tu punto de partida</h2>
<p>Haz una serie de cada ejercicio hasta casi la fatiga con buena técnica. Toma aproximadamente la mitad de esa cifra como total diario, repartido en varias series cortas.</p>
<ul>
<li>Si puedes hacer 10 flexiones, empieza con 5 por serie, varias veces al día.</li>
<li>Si puedes hacer 20 sentadillas, empieza con 10 por serie.</li>
</ul>
[[m_pushup.jpg|Flexiones]]
<h2>Un plan para principiantes</h2>
<ul>
<li><strong>Semanas 1–2:</strong> 20–30 repeticiones en total de cada ejercicio al día.</li>
<li><strong>Semanas 3–4:</strong> 40–60 repeticiones en total.</li>
<li><strong>Después:</strong> aumenta alrededor de un 10 % por semana mientras la técnica siga limpia.</li>
</ul>
[[m_squat.jpg|Sentadillas]]
<h2>Cómo hacerlo más fácil o más difícil</h2>
<ul>
<li><strong>Más fácil:</strong> flexiones de rodillas, flexiones con las manos en un banco, sentadillas hasta una silla.</li>
<li><strong>Más difícil:</strong> tempo más lento, flexiones con agarre ancho o cerrado, sentadillas con salto.</li>
</ul>
<h2>Descanso y recuperación</h2>
<p>La práctica diaria es posible si el volumen es bajo. Si notas agujetas o cansancio, descansa un día o haz un día más ligero. El dolor en las articulaciones es una señal para parar.</p>
<p>La app TonnAIM, en desarrollo, te permite añadir repeticiones con un solo toque y ver cómo tu objetivo diario pasa de rojo a naranja y a verde.</p>
""",
}

POSTS_ES["plank-technique-and-progression"] = {
 "title": "La plancha: técnica correcta y un plan de 20 segundos a 2 minutos",
 "desc": "Cómo hacer bien una plancha, errores comunes y un plan de progresión de 4 semanas de 20 segundos a 2 minutos.",
 "body": """
<p>La plancha trabaja a la vez el core, los hombros y los glúteos. Hecha correctamente es segura y eficaz; hecha mal solo sobrecarga la zona lumbar. La calidad importa más que el tiempo.</p>
<h2>Técnica correcta</h2>
<ol>
<li>Apoya los antebrazos en el suelo con los codos bajo los hombros.</li>
<li>Extiende las piernas hacia atrás, apoyándote en las puntas de los pies.</li>
<li>Mantén una línea recta desde la cabeza hasta los talones.</li>
<li>Aprieta los glúteos y mete suavemente el abdomen.</li>
<li>Mira al suelo y respira de forma constante.</li>
</ol>
[[m_plank.jpg|La plancha sobre los antebrazos]]
<h2>Errores comunes</h2>
<ul>
<li><strong>Caderas caídas,</strong> que sobrecargan la zona lumbar.</li>
<li><strong>Caderas demasiado altas,</strong> que convierten la plancha en un estiramiento.</li>
<li><strong>Contener la respiración.</strong></li>
<li><strong>Perseguir el tiempo con mala técnica.</strong> Termina la serie cuando tu forma se rompa.</li>
</ul>
<h2>Un plan de 4 semanas</h2>
<ul>
<li><strong>Semana 1:</strong> 3 × 20–30 segundos, 4 días por semana.</li>
<li><strong>Semana 2:</strong> 3 × 30–45 segundos.</li>
<li><strong>Semana 3:</strong> 3 × 45–60 segundos.</li>
<li><strong>Semana 4:</strong> 2–3 × 60–90 segundos; mantener 2 minutos es un buen objetivo.</li>
</ul>
<p>Si resulta demasiado difícil, empieza de rodillas.</p>
<h2>Variantes</h2>
<p>La plancha lateral trabaja los oblicuos y los estabilizadores.</p>
[[m_sideplank.jpg|Plancha lateral con un brazo elevado]]
<p>La app TonnAIM, en desarrollo, tiene un modo plancha con cronómetro y récords o con cuenta atrás de tiempo fijo.</p>
""",
}

POSTS_ES["build-a-daily-exercise-habit"] = {
 "title": "Cómo crear un hábito diario de ejercicio que perdure",
 "desc": "Pasos prácticos para crear un hábito diario de ejercicio: empezar poco a poco, usar señales, seguir las rachas y planificar días de descanso sin perder la motivación.",
 "body": """
<p>La mayoría de las personas no fracasan en el ejercicio por falta de fuerza de voluntad, sino porque el plan es demasiado grande. Un hábito se consolida cuando es pequeño, concreto y fácil de repetir.</p>
<h2>Cinco principios</h2>
<ol>
<li><strong>Empieza diminuto.</strong> Cinco minutos al día es mejor que una hora que abandonas a la semana.</li>
<li><strong>Átalo a una señal.</strong> Hazlo justo después de algo que ya haces a diario, como cepillarte los dientes.</li>
<li><strong>Hazlo evidente.</strong> Deja las zapatillas o la esterilla donde las veas.</li>
<li><strong>Regístralo.</strong> Una racha visible motiva, así que marca cada día cumplido.</li>
<li><strong>Nunca falles dos veces.</strong> Un día saltado está bien; dos seguidos empiezan un nuevo hábito de saltarse.</li>
</ol>
[[m_burpee.jpg|Burpees, un ejercicio corto de alta intensidad]]
<h2>Ejemplo: una tanda diaria de 10 minutos</h2>
<ul>
<li>10 sentadillas</li>
<li>10 flexiones (o flexiones de rodillas)</li>
<li>20 segundos de plancha</li>
</ul>
<p>Repite dos o tres rondas.</p>
<h2>Planifica los días de descanso</h2>
<p>El descanso forma parte del entrenamiento. Decide de antemano qué días son de descanso y trátalos como parte del plan para que no rompan tu racha.</p>
<h2>Cuando baja la motivación</h2>
<ul>
<li>Haz la versión más pequeña, aunque sea un minuto.</li>
<li>Recuerda por qué empezaste.</li>
<li>Varía los ejercicios para mantener el interés.</li>
</ul>
<p>La app TonnAIM, en desarrollo, está construida sobre esta misma idea: ejercicios diarios con un botón «+5», rachas de días, rangos y hasta dos días de descanso por semana que no rompen la racha.</p>
""",
}
