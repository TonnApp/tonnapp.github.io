# Іспанська версія, порція 3: хаби «Estiramientos», «Al aire libre», «Respiración» та 5 статей, що лишалися. Доповнює словники з blog_es.py.
from blog_es import HUB_ES, POSTS_ES

HUB_ES["stretching"] = {
 "nav": "Estiramientos",
 "title": "Estiramientos y flexibilidad: splits, vuelta a la calma, rutinas | Tonn",
 "desc": "Guías prácticas de estiramientos: mejorar la flexibilidad en 30 días, los splits, estirar después de entrenar, la vuelta a la calma y el cuidado de la espalda.",
 "h1": "Estiramientos y flexibilidad: todas las guías",
 "intro": ["La flexibilidad mejora con una práctica regular y paciente, no con estiramientos extremos. Estas guías muestran cómo calentar, qué estiramientos son los más importantes y con qué frecuencia practicar, desde un sencillo plan de 30 días hasta los splits frontal y lateral.",
           "Estira hasta una tensión leve, nunca hasta el dolor, y respira despacio. Los músculos calientes se estiran más y con menos riesgo, así que estira después de un breve calentamiento o de un entrenamiento."],
 "groups": ["Flexibilidad y splits", "Alrededor de tus entrenamientos y para la espalda"],
 "app_h": "Estira con una app",
 "app_p": "TonnYog es una app de yoga sin conexión para Android con programas de 30 días, práctica con guía por voz, una guía de posturas con imágenes y un creador de tus propias rutinas.",
}

HUB_ES["outdoor"] = {
 "nav": "Al aire libre",
 "title": "Entrenar al aire libre: barra, pasos, correr para principiantes | Tonn",
 "desc": "Guías prácticas para entrenar al aire libre: barra de dominadas y paralelas, pasos diarios, correr por intervalos y calentamiento para correr.",
 "h1": "Entrenar al aire libre: todas las guías",
 "intro": ["Los parques, los patios y las calles son un gimnasio gratuito. Estas guías te ayudan a empezar en la barra y las paralelas, a elegir un objetivo diario de pasos, a progresar corriendo con intervalos y a calentar correctamente.",
           "Revisa el equipamiento antes de usarlo, usa calzado adecuado y aumenta la carga de forma gradual."],
 "groups": ["Barras y peso corporal", "Caminar y correr"],
 "app_h": "Entrenar al aire libre con una app",
 "app_p": "TonnWorkout está en desarrollo. Incluirá programas de barra y paralelas, calentamientos para correr, objetivos diarios de pasos y distancia y un gráfico de 14 días.",
}

HUB_ES["breathing"] = {
 "nav": "Respiración",
 "title": "Respiración y meditación: técnicas para la calma y el sueño | Tonn",
 "desc": "Guías prácticas de ejercicios de respiración y meditación: cuatro técnicas sencillas, un círculo de respiración guiada, un reinicio antiestrés de 3 minutos, respirar antes de dormir y meditación para principiantes.",
 "h1": "Respiración y meditación: todas las guías",
 "intro": ["Respirar de forma lenta y constante indica al sistema nervioso que estás a salvo, por eso los ejercicios de respiración son populares para relajarse, antes de dormir y en momentos de estrés. Estas guías te ofrecen técnicas sencillas que puedes probar en pocos minutos, además de una suave introducción a la meditación.",
           "Nunca te esfuerces: la respiración debe sentirse fácil y silenciosa. Si un ejercicio te marea o te resulta incómodo, vuelve a la respiración normal. Estas prácticas favorecen la relajación y no son un tratamiento médico."],
 "groups": ["Técnicas de respiración", "Meditación"],
 "app_h": "Respiración y meditación con una app",
 "app_p": "TonnYog es una app de yoga sin conexión para Android con programas de 30 días, práctica con guía por voz, una guía de posturas con imágenes y un creador de tus propias rutinas.",
}

POSTS_ES["pull-up-bar-and-parallel-bars-for-beginners"] = {
 "title": "Barra y paralelas para principiantes: por dónde empezar",
 "desc": "Cómo empezar a entrenar en la barra y las paralelas: variantes más fáciles, un primer plan y errores comunes que evitar.",
 "body": """
<p>Las barras al aire libre son una de las formas más accesibles de entrenamiento de fuerza. No necesitas hacer una dominada completa el primer día: hay pasos más fáciles que te llevan hasta ella.</p>
<h2>Dominadas: primero las opciones más fáciles</h2>
<ul>
<li><strong>Colgarse de la barra:</strong> cuélgate de la barra de 10 a 30 segundos para desarrollar el agarre y la fuerza de los hombros.</li>
<li><strong>Dominadas negativas:</strong> salta a la posición alta y baja despacio durante 3–5 segundos.</li>
<li><strong>Dominadas asistidas:</strong> usa una banda o mantén los pies sobre un apoyo bajo.</li>
<li><strong>Remo invertido</strong> bajo una barra baja.</li>
</ul>
[[m_pullup.jpg|Dominadas en una barra]]
<h2>Paralelas</h2>
<ul>
<li><strong>Mantenimiento en apoyo:</strong> mantén el cuerpo sobre las barras con los brazos rectos de 10 a 20 segundos.</li>
<li><strong>Fondos negativos:</strong> baja despacio y luego sube con un paso o un salto.</li>
<li><strong>Fondos en banco</strong> como paso más fácil.</li>
</ul>
[[p_dip.jpg|Fondos en paralelas]]
<h2>Un primer plan semanal</h2>
<ul>
<li>Dos o tres sesiones por semana con un día de descanso entre ellas.</li>
<li>3 series de 3–5 repeticiones negativas de cada ejercicio, más un mantenimiento.</li>
<li>Añade una repetición por semana cuando el nivel anterior te resulte fácil.</li>
</ul>
<h2>Seguridad</h2>
<ul>
<li>Comprueba que la barra esté estable y la superficie seca.</li>
<li>Calienta los hombros y las muñecas.</li>
<li>No des tirones con el cuerpo; controla el movimiento.</li>
</ul>
<p>La app TonnWorkout, en desarrollo, incluye programas de barra y paralelas para entrenar al aire libre.</p>
""",
}

POSTS_ES["how-many-steps-per-day"] = {
 "title": "Cuántos pasos al día necesitas y cómo contarlos",
 "desc": "Cuántos pasos al día son un buen objetivo, cómo aumentarlos poco a poco y cómo seguir los pasos y la distancia.",
 "body": """
<p>Caminar es el ejercicio más fácil de encajar en el día. Un objetivo citado con frecuencia es el de 10 000 pasos, pero es una cifra redonda cómoda, no una regla. Los estudios sugieren que los beneficios para la salud empiezan muy por debajo de esa cifra y que, en general, más pasos ayudan hasta cierto punto.</p>
<h2>Elegir tu objetivo</h2>
<ul>
<li><strong>Inicio sedentario:</strong> mide tu media actual durante una semana y añade 1000 pasos.</li>
<li><strong>Salud general:</strong> entre 7000 y 10 000 pasos al día es un objetivo razonable para muchos adultos.</li>
<li><strong>Pérdida de peso o forma física:</strong> una cifra mayor combinada con ejercicio y hábitos alimentarios.</li>
</ul>
<h2>Formas de añadir pasos</h2>
<ul>
<li>Camina 10 minutos después de cada comida.</li>
<li>Bájate una parada antes o aparca más lejos.</li>
<li>Atiende las llamadas mientras caminas.</li>
<li>Usa las escaleras en lugar del ascensor.</li>
</ul>
[[m_lunge.jpg|Las zancadas desarrollan la fuerza de las piernas que respalda caminar más]]
<h2>Sigue los pasos y la distancia</h2>
<p>Un teléfono o un reloj cuenta los pasos; un total semanal es más útil que un solo día. Anota también la distancia si corres o haces senderismo, y observa tu tendencia de 14 días.</p>
<h2>Escucha a tu cuerpo</h2>
<p>Aumenta poco a poco, usa calzado cómodo y descansa si tienes dolor en las articulaciones o en los pies. Si tienes una enfermedad, pregunta a tu médico por un nivel seguro.</p>
<p>La app TonnWorkout, en desarrollo, tiene objetivos diarios de pasos y distancia, entrada manual para cualquier día y un gráfico de 14 días.</p>
""",
}

POSTS_ES["interval-running-for-beginners"] = {
 "title": "Correr por intervalos para principiantes: tu primer mes",
 "desc": "Un plan de intervalos de correr y caminar para principiantes durante las primeras cuatro semanas: cómo empezar, cómo progresar y cómo evitar lesiones.",
 "body": """
<p>Si nunca has corrido, o llevas mucho tiempo sin hacerlo, alternar correr y caminar es la forma más segura de empezar. Desarrolla la resistencia sin sobrecargar las articulaciones ni los tendones.</p>
<h2>Antes de empezar</h2>
<ul>
<li>Usa zapatillas de correr que te queden bien.</li>
<li>Elige una superficie plana y blanda si es posible.</li>
<li>Camina a paso ligero durante cinco minutos primero.</li>
<li>Corre a un ritmo en el que aún puedas hablar con frases cortas.</li>
</ul>
<h2>Plan de cuatro semanas (tres sesiones por semana)</h2>
<ul>
<li><strong>Semana 1:</strong> 1 minuto corriendo, 2 minutos caminando, 8 veces.</li>
<li><strong>Semana 2:</strong> 2 minutos corriendo, 2 minutos caminando, 6 veces.</li>
<li><strong>Semana 3:</strong> 3 minutos corriendo, 2 minutos caminando, 5 veces.</li>
<li><strong>Semana 4:</strong> 5 minutos corriendo, 1–2 minutos caminando, 4 veces.</li>
</ul>
<p>Descansa o camina los demás días. Si una semana te resulta demasiado dura, repítela antes de seguir.</p>
[[m_jumpsquat.jpg|Las sentadillas con salto desarrollan la fuerza explosiva de las piernas para correr]]
<h2>Apoya tu carrera</h2>
<ul>
<li>Fortalece las piernas y el core dos veces por semana con sentadillas, zancadas y planchas.</li>
<li>Estira después de cada carrera.</li>
<li>Aumenta el tiempo total en no más de un 10 % por semana, aproximadamente.</li>
</ul>
<h2>Señales de alerta</h2>
<p>El dolor agudo, o el que empeora durante la carrera o dura varios días, son motivos para parar y descansar. Consulta a un médico si persiste.</p>
<p>La app TonnWorkout, en desarrollo, incluye programas rápidos de carrera por intervalos, calentamiento antes de correr y vuelta a la calma.</p>
""",
}

POSTS_ES["warm-up-before-running-and-cool-down"] = {
 "title": "Calentamiento antes de correr y vuelta a la calma después: una rutina sencilla",
 "desc": "Un calentamiento de 5 minutos antes de correr y una vuelta a la calma de 5 minutos después: los ejercicios, el orden y por qué importan.",
 "body": """
<p>Un buen calentamiento prepara los músculos, las articulaciones y el corazón para el esfuerzo, mientras que la vuelta a la calma devuelve el cuerpo al reposo y ayuda a la flexibilidad. Juntos llevan unos diez minutos y pueden reducir la probabilidad de molestias.</p>
<h2>Calentamiento (5 minutos)</h2>
<ol>
<li><strong>Caminata rápida (2 minutos)</strong> para elevar poco a poco el ritmo cardíaco.</li>
<li><strong>Balanceos de piernas (10 con cada pierna)</strong> hacia delante y hacia los lados.</li>
<li><strong>Zancadas caminando o pasos de zancada (10–12)</strong> para abrir las caderas.</li>
<li><strong>Círculos de tobillos y caderas</strong> para la movilidad articular.</li>
<li><strong>Trote suave</strong> durante el último minuto.</li>
</ol>
[[lunge.jpg|Estocada baja, una apertura suave de cadera]]
<p>Guarda los estiramientos estáticos largos para después de correr. Antes, elige movimientos dinámicos.</p>
<h2>Vuelta a la calma (5 minutos)</h2>
<ol>
<li><strong>Caminata lenta (2–3 minutos)</strong> hasta que la respiración se asiente.</li>
<li><strong>Estiramiento de gemelos</strong> 30 segundos por pierna.</li>
<li><strong>Estiramiento de cuádriceps</strong> 30 segundos por pierna.</li>
<li><strong>Estiramientos de isquiotibiales y caderas</strong> 30 segundos cada uno.</li>
</ol>
[[quadwall.jpg|Estiramiento de cuádriceps de pie junto a la pared]]
[[calfwall.jpg|Estiramiento de gemelos junto a la pared]]
<h2>Errores comunes</h2>
<ul>
<li>Empezar a toda velocidad con los músculos fríos.</li>
<li>Parar en seco tras una carrera dura y sentarte de inmediato.</li>
<li>Saltarse la rutina en carreras cortas; es justo cuando es más fácil hacerla.</li>
</ul>
<p>La app TonnWorkout, en desarrollo, ofrece programas listos de calentamiento y vuelta a la calma para las carreras.</p>
""",
}

POSTS_ES["why-offline-fitness-apps-are-better"] = {
 "title": "Por qué las apps de fitness sin conexión son más cómodas",
 "desc": "Las ventajas de las apps de fitness sin conexión: sin necesidad de internet, mejor privacidad, sin interrupciones y menor uso de datos y batería.",
 "body": """
<p>Muchas apps de fitness necesitan una conexión constante, una cuenta y una suscripción. Las apps sin conexión adoptan otro enfoque: todo lo que necesitas está en tu dispositivo. Aquí tienes por qué eso resulta cómodo.</p>
<h2>Ventajas de las apps sin conexión</h2>
<ul>
<li><strong>Funcionan en cualquier lugar.</strong> En casa, en el parque, en un avión o en un sitio con poca señal.</li>
<li><strong>Sin interrupciones.</strong> Sin vídeos que se cortan, sin fallos de carga y, en una app bien diseñada, sin anuncios entre ejercicios.</li>
<li><strong>Privacidad.</strong> Tus entrenamientos y tu peso pueden quedarse en tu teléfono, no en el servidor de una empresa.</li>
<li><strong>Ahorran datos y batería.</strong> Sin streaming ni sincronización constante en segundo plano.</li>
<li><strong>Sin barrera de cuenta.</strong> Puedes empezar de inmediato.</li>
</ul>
[[m_squat.jpg|Instrucciones de ejercicios guardadas en el dispositivo]]
<h2>Qué buscar</h2>
<ul>
<li>Todos los ejercicios e imágenes incluidos en la app, no transmitidos por internet.</li>
<li>Instrucciones por voz o por texto que funcionen sin internet.</li>
<li>Un seguimiento local del progreso con historial y gráficos.</li>
<li>Opciones para compartir o guardar copias de los programas como archivo.</li>
</ul>
<h2>Contrapartidas</h2>
<p>Las apps sin conexión normalmente no ofrecen sincronización en la nube ni redes sociales. Si cambias de teléfono, comprueba cómo funciona la copia de seguridad.</p>
<h2>El enfoque de Tonn</h2>
<p>Todas las apps de Tonn están creadas para funcionar sin conexión: TonnYog y TonnAIM están disponibles ahora en Google Play, y TonnProSport, TonnPower, TonnFit, TonnWorkout y TonnCalis están en desarrollo.</p>
""",
}
