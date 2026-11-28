# Іспанська версія блогу й хабів (порція 1: хаб «Yoga» і 15 статей). Підключається в build.py (цикл по мовах).
# Додавати порціями у blog_es_2.py, blog_es_3.py (з blog_es import HUB_ES, POSTS_ES). Звертання — на «tú».
# Формат тіла статті такий самий, як в posts.py: [[файл.jpg|підпис]] — картинка з img/blog/.
# Назви програм TonnYog — як в іспанському застосунку (data/standardPrograms.ts).

BLOG_T_ES = {"blog": "Blog", "title": "Blog de Tonn – yoga, estiramientos y respiración: guías prácticas",
             "desc": "Guías prácticas sobre yoga para principiantes, estiramientos, respiración y hábitos saludables del equipo de las apps Tonn.",
             "h1": "Blog de Tonn", "lead": "Guías prácticas sobre yoga, estiramientos y respiración.", "min": "min de lectura",
             "related": "Más artículos", "tryh": "Practica con la app", "get": "Descargar en Google Play",
             "soon": "está en desarrollo", "tryy": "Mientras tanto, prueba las posturas en TonnYog", "pub": "Publicado"}

DISCLAIMER_ES = ("Este artículo es solo informativo y no constituye consejo médico. Si estás embarazada, tienes una lesión o una enfermedad, "
                 "consulta con un médico antes de empezar. Detén cualquier ejercicio que cause dolor agudo, mareo o entumecimiento.")

HUB_ES = {}

HUB_ES["yoga"] = {
 "nav": "Yoga",
 "title": "Yoga: consejos, posturas, estiramientos y respiración | Tonn",
 "desc": "Un compendio de guías prácticas de yoga: rutinas para principiantes, yoga matutino y nocturno, cuidado de la espalda, flexibilidad, splits, respiración y meditación.",
 "h1": "Yoga: todas las guías",
 "intro": ["El yoga es una práctica de movimiento, respiración y atención. Puede ser tan suave como un estiramiento de diez minutos por la noche o tan exigente como una larga secuencia de fuerza. En esta página reunimos nuestras guías prácticas para que encuentres el punto de partida adecuado y sigas un camino claro.",
           "¿No sabes por dónde empezar? Comienza con el plan para principiantes, añade una rutina corta de mañana o de noche y usa las guías de respiración para relajarte. Muévete siempre en un rango cómodo y para si algo duele."],
 "groups": ["Primeros pasos y rutinas diarias", "Flexibilidad, estiramientos y splits", "Respiración y meditación"],
 "app_h": "Practica yoga con una app",
 "app_p": "TonnYog es una app de yoga sin conexión para Android con programas de 30 días, práctica con guía por voz, una guía de posturas con imágenes y un creador de tus propias rutinas.",
}

POSTS_ES = {}

POSTS_ES["yoga-for-beginners-at-home"] = {
 "title": "Yoga para principiantes en casa: un plan sencillo de 30 días",
 "desc": "Empieza a practicar yoga en casa con un plan sencillo de 30 días para principiantes: con qué frecuencia practicar, qué posturas aprender primero y cómo evitar los errores comunes.",
 "body": """
<p>No necesitas un estudio, material especial ni flexibilidad para empezar con el yoga. Un rincón tranquilo, una esterilla (o una alfombra firme) y 10–15 minutos son suficientes. Esta guía muestra qué preparar, qué posturas aprender primero y cómo crear un hábito de 30 días que realmente puedas mantener.</p>
<h2>Antes de empezar</h2>
<ul>
<li><strong>Espacio y tiempo.</strong> Elige un lugar donde puedas extender los brazos hacia los lados. Practica con el estómago vacío o dos horas después de comer.</li>
<li><strong>Ropa.</strong> Cualquiera que te permita moverte con libertad. El yoga se practica descalzo.</li>
<li><strong>Objetivo.</strong> Al principio apunta a tres o cuatro sesiones por semana. Una práctica corta y regular es mejor que una sesión larga al mes.</li>
<li><strong>Respiración.</strong> Respira por la nariz, con suavidad y sin contener el aire. Si no puedes respirar con calma en una postura, afloja un poco.</li>
</ul>
<h2>Seis posturas para aprender primero</h2>
<p><strong>1. Perro boca abajo.</strong> Estira la parte posterior de las piernas y los hombros. Dobla ligeramente las rodillas si los isquiotibiales están tensos y empuja el suelo con las manos.</p>
[[dog.jpg|Perro boca abajo]]
<p><strong>2. Gato-vaca.</strong> Un calentamiento suave de la columna a cuatro apoyos: redondea la espalda al exhalar y eleva el pecho al inhalar.</p>
[[catcow.jpg|Postura del gato y la vaca]]
<p><strong>3. Esfinge.</strong> Una flexión suave hacia atrás que abre el pecho y fortalece la zona lumbar sin esfuerzo.</p>
[[sphinx.jpg|Postura de la esfinge]]
<p><strong>4. Estocada baja.</strong> Abre las caderas y fortalece las piernas. Mantén la rodilla delantera sobre el tobillo y los hombros relajados; apoya la rodilla trasera en el suelo si necesitas más soporte.</p>
[[lunge.jpg|Estocada baja]]
<p><strong>5. Postura del niño.</strong> Una postura de descanso a la que volver cuando necesites una pausa. Siéntate sobre los talones, estira los brazos hacia delante y apoya la frente en el suelo.</p>
[[child.jpg|Postura del niño, una postura de descanso]]
<p><strong>6. Mariposa.</strong> Una postura sentada para las caderas. Siéntate erguido y deja que las rodillas caigan de forma natural; no las empujes hacia abajo.</p>
<h2>El plan de 30 días</h2>
<ul>
<li><strong>Días 1–7: fundamentos.</strong> 10–15 minutos. Aprende las seis posturas anteriores, mantén cada una de 3 a 5 respiraciones y termina con un breve descanso tumbado boca arriba.</li>
<li><strong>Días 8–14: añade estocadas y flexiones hacia delante.</strong> 15 minutos. Repite la secuencia en ambos lados y añade un minuto de respiración tranquila al final.</li>
<li><strong>Días 15–21: fuerza y equilibrio.</strong> 15–20 minutos. Mantén las posturas un poco más (5–8 respiraciones).</li>
<li><strong>Días 22–30: flujo.</strong> 20 minutos. Enlaza las posturas en una secuencia fluida y termina con cinco minutos de relajación.</li>
</ul>
<p>Descansa uno o dos días por semana. Si te saltas un día, simplemente continúa donde lo dejaste; no intentes recuperarlo.</p>
<h2>Errores comunes de principiante</h2>
<ul>
<li>Forzar una postura para que se parezca a la foto. El objetivo no es la profundidad, sino respirar con comodidad.</li>
<li>Contener la respiración o respirar en bocanadas cortas.</li>
<li>Saltarse el calentamiento y el enfriamiento.</li>
<li>Practicar con dolor agudo. Un estiramiento debe sentirse como una tensión suave, nunca como dolor.</li>
<li>Compararte con los demás. Cada cuerpo es diferente.</li>
</ul>
<h2>Cómo hacerlo más fácil</h2>
<p>Un programa ya preparado elimina la parte más difícil: decidir qué hacer cada día. La app TonnYog tiene un curso de 30 días para principiantes, práctica con guía por voz, una guía de posturas con imágenes y funciona totalmente sin conexión, así que puedes practicar en cualquier lugar.</p>
""",
}

POSTS_ES["morning-yoga-10-minute-routine"] = {
 "title": "Yoga por la mañana: una rutina de 10 minutos para empezar el día",
 "desc": "Una rutina sencilla de yoga matutino de 10 minutos: posturas suaves para despertar el cuerpo, mejorar la concentración y dar un tono tranquilo al día.",
 "body": """
<p>Diez minutos de movimiento suave por la mañana pueden despertar las articulaciones rígidas, mejorar la circulación y darte un comienzo tranquilo antes de que el día se llene de ocupaciones. No necesitas esterilla ni experiencia: las posturas siguientes son fáciles y se pueden hacer junto a la cama.</p>
<h2>Antes de empezar</h2>
<ul>
<li>Bebe un vaso de agua y abre una ventana si puedes.</li>
<li>Muévete despacio. Por la mañana el cuerpo está más rígido que por la noche, así que nunca fuerces un estiramiento.</li>
<li>Respira por la nariz y une cada movimiento a una respiración.</li>
</ul>
<h2>La rutina</h2>
<p><strong>1. Estiramiento de pie con los brazos arriba (1 minuto).</strong> Ponte de pie, inhala y eleva los brazos sobre la cabeza, exhala y bájalos. Repite despacio cinco o seis veces para despertar los hombros y los costados.</p>
[[reach.jpg|Estiramiento de pie con los brazos arriba]]
<p><strong>2. Flexión hacia delante de pie (1 minuto).</strong> Inclínate desde las caderas, deja la cabeza colgar pesada y dobla las rodillas todo lo que necesites. Respira hondo y deja que la parte posterior de las piernas se suelte.</p>
[[fold.jpg|Flexión hacia delante de pie]]
<p><strong>3. Gato-vaca (2 minutos).</strong> A cuatro apoyos, redondea la espalda al exhalar y eleva el pecho al inhalar. Calienta la columna con suavidad.</p>
[[catcow.jpg|Postura del gato y la vaca]]
<p><strong>4. Perro boca abajo (1–2 minutos).</strong> Empuja el suelo y «pedalea» con los pies, doblando una rodilla cada vez. Esta postura estira toda la parte posterior del cuerpo.</p>
[[dog.jpg|Perro boca abajo]]
<p><strong>5. Estocada baja (1 minuto por lado).</strong> Abre la parte delantera de la cadera y los muslos. Mantén el torso erguido.</p>
<p><strong>6. Postura del niño (1 minuto).</strong> Descansa, respira y fíjate una intención para el día.</p>
<h2>Conviértelo en un hábito</h2>
<p>Haz la rutina a la misma hora cada mañana, justo después de despertar o de cepillarte los dientes. Corto y constante es mejor que largo y ocasional. Si te saltas un día, simplemente continúa a la mañana siguiente.</p>
<p>La app TonnYog tiene programas rápidos como «Calentamiento matutino», con guía por voz, para que no tengas que mirar la pantalla.</p>
""",
}

POSTS_ES["bedtime-yoga-for-better-sleep"] = {
 "title": "Yoga antes de dormir: 5 posturas para conciliar el sueño más rápido",
 "desc": "Cinco posturas suaves de yoga antes de acostarte para soltar la tensión, ralentizar la respiración y preparar el cuerpo para un sueño reparador.",
 "body": """
<p>Una rutina nocturna tranquila le dice a tu cuerpo que es hora de descansar. El yoga suave y lento antes de dormir libera la tensión del día y ralentiza la respiración, lo que a muchas personas les ayuda a conciliar el sueño. Mantén la luz tenue, la habitación cálida y el ritmo pausado.</p>
<h2>Cinco posturas para la noche</h2>
<p><strong>1. Piernas en la pared (3–5 minutos).</strong> Túmbate boca arriba con las piernas apoyadas en una pared. Es una postura reparadora clásica para piernas cansadas.</p>
[[legsup.jpg|Piernas en la pared]]
<p><strong>2. Postura del niño (1–2 minutos).</strong> Siéntate sobre los talones y apoya la frente en el suelo. Respira hacia la espalda.</p>
[[child.jpg|Postura del niño]]
<p><strong>3. Bebé feliz (1 minuto).</strong> Boca arriba, sujeta los pies o las espinillas y balancéate suavemente de lado a lado para soltar la zona lumbar y las caderas.</p>
[[happy.jpg|Postura del bebé feliz]]
<p><strong>4. Torsión reclinada (1 minuto por lado).</strong> Deja caer las rodillas hacia un lado mientras los hombros permanecen en el suelo. Una torsión suave alivia la columna.</p>
[[recltwist.jpg|Torsión reclinada]]
<p><strong>5. Mariposa reclinada (2–3 minutos).</strong> Junta las plantas de los pies y deja que las rodillas se abran. Apóyalas con cojines si es necesario.</p>
<h2>Termina con la respiración</h2>
<p>Túmbate boca arriba y respira de modo que la exhalación sea un poco más larga que la inhalación, por ejemplo, inhala contando cuatro y exhala contando seis. Tras cinco minutos probablemente te sentirás más pesado y tranquilo.</p>
<h2>Consejos</h2>
<ul>
<li>Evita estiramientos profundos o intensos antes de dormir; pueden ser demasiado estimulantes.</li>
<li>Apaga las pantallas al menos 30 minutos antes de terminar.</li>
<li>Haz la rutina a diario para que se convierta en una señal de sueño.</li>
</ul>
<p>La app TonnYog incluye el programa «Calmante nocturno», creado precisamente para esto.</p>
""",
}

POSTS_ES["yoga-for-back-pain-office-workers"] = {
 "title": "Yoga para la espalda: ejercicios suaves para quien trabaja sentado",
 "desc": "Ejercicios suaves de yoga para la espalda tras muchas horas sentado: cómo aliviar la rigidez, qué posturas elegir y qué evitar.",
 "body": """
<p>Las largas horas ante el escritorio tensan las caderas, redondean los hombros y dejan rígida la zona lumbar. El yoga suave puede devolver movilidad y aliviar la tensión cotidiana. Este artículo trata la rigidez habitual, no lesiones ni dolores graves: si tienes dolor de espalda agudo, entumecimiento o una afección diagnosticada, habla con un médico antes de hacer ejercicio.</p>
<h2>Posturas suaves para probar</h2>
<p><strong>Gato-vaca.</strong> Mueve toda la columna. Haz de 8 a 10 rondas lentas al ritmo de la respiración.</p>
[[catcow.jpg|Postura del gato y la vaca]]
<p><strong>Postura del niño.</strong> Alarga la espalda y descansa los músculos. Quédate de 5 a 8 respiraciones.</p>
[[child.jpg|Postura del niño]]
<p><strong>Cobra baja.</strong> Una pequeña y suave flexión hacia atrás que despierta los músculos de la espalda. Mantén los codos cerca del cuerpo y el cuello largo.</p>
[[cobra.jpg|Postura de la cobra baja]]
<p><strong>Rodillas al pecho.</strong> Tumbado boca arriba, abraza las rodillas y balancéate suavemente para soltar la zona lumbar.</p>
[[kneeschest.jpg|Rodillas al pecho]]
<p><strong>Torsión reclinada.</strong> Una rotación suave para la columna y los costados.</p>
<h2>Cómo practicar</h2>
<ul>
<li>Haz una secuencia corta cada día, idealmente por la noche o durante una pausa.</li>
<li>Muévete despacio y mantente en un rango cómodo.</li>
<li>Levántate y muévete cada 45–60 minutos sentado; ninguna postura compensa un día entero sin movimiento.</li>
</ul>
<h2>Qué evitar</h2>
<ul>
<li>Flexiones profundas hacia delante con las piernas rectas si la zona lumbar es sensible; dobla las rodillas en su lugar.</li>
<li>Forzar torsiones o flexiones profundas hacia atrás.</li>
<li>Cualquier movimiento que cause dolor agudo, hormigueo o entumecimiento en las piernas.</li>
</ul>
<p>La app TonnYog tiene un programa rápido «Espalda sana» y una guía de posturas con descripciones paso a paso.</p>
""",
}

POSTS_ES["yoga-for-men-myths-and-benefits"] = {
 "title": "Yoga para hombres: mitos, beneficios y por dónde empezar",
 "desc": "Yoga para hombres: mitos comunes sobre la flexibilidad, los beneficios para la fuerza y la recuperación, y un plan sencillo para empezar.",
 "body": """
<p>Muchos hombres evitan el yoga por unos cuantos mitos persistentes. En realidad, el yoga es un complemento práctico para el entrenamiento de fuerza, correr y el trabajo de oficina. Aquí tienes lo que es cierto y cómo empezar.</p>
<h2>Mitos comunes</h2>
<ul>
<li><strong>«No soy lo bastante flexible».</strong> El yoga es cómo te vuelves flexible. Nadie necesita empezar siéndolo.</li>
<li><strong>«No es lo bastante duro».</strong> Mantener una estocada o una plancha durante un minuto con respiración constante es exigente.</li>
<li><strong>«Es solo para mujeres».</strong> El yoga lo practicaron sobre todo hombres durante siglos y lo usan muchos deportistas.</li>
</ul>
<h2>Qué te aporta</h2>
<ul>
<li>Mejor rango de movimiento en caderas y hombros, que a menudo limitan las sentadillas y los press.</li>
<li>Un núcleo más fuerte y mejor equilibrio.</li>
<li>Respiración más tranquila y recuperación mental más rápida tras días estresantes.</li>
</ul>
<h2>Por dónde empezar</h2>
<p><strong>El perro boca abajo</strong> estira la parte posterior de las piernas y los hombros.</p>
[[dog.jpg|Perro boca abajo]]
<p><strong>La estocada baja</strong> abre los flexores de la cadera, que se acortan al estar sentado.</p>
[[lunge.jpg|Estocada baja]]
<p><strong>La paloma</strong> es una apertura profunda de cadera; entra poco a poco y usa cojines como apoyo.</p>
[[pigeon.jpg|Postura de la paloma]]
<p>Empieza con dos o tres sesiones por semana de 15–20 minutos, en días de descanso o después de entrenar. Añade una sesión más larga cuando te sientas cómodo.</p>
<p>TonnYog tiene programas para principiantes y para avanzados; puedes elegir una rutina corta para después del gimnasio.</p>
""",
}

POSTS_ES["how-long-to-hold-yoga-poses"] = {
 "title": "¿Cuánto tiempo hay que mantener cada postura de yoga?",
 "desc": "Cuánto tiempo mantener las posturas de yoga: pautas sencillas para principiantes según el tipo de postura, señales de que debes salir y cómo aumentar el tiempo con seguridad.",
 "body": """
<p>Una de las preguntas más frecuentes de los principiantes es cuánto tiempo quedarse en cada postura. No hay un número mágico, pero sí pautas razonables. La mejor medida es tu respiración: si puedes respirar con calma y fluidez, puedes quedarte; si la respiración se vuelve entrecortada, es hora de salir.</p>
<h2>Guía rápida</h2>
<ul>
<li><strong>Principiantes, la mayoría de posturas:</strong> 15–30 segundos, unas 3–5 respiraciones lentas.</li>
<li><strong>Posturas de pie</strong> (como Guerrero II): 30–60 segundos por lado.</li>
<li><strong>Posturas de equilibrio</strong> (como el Árbol): 15–30 segundos por lado. El equilibrio cansa, así que menos tiempo está bien.</li>
<li><strong>Posturas sentadas y flexiones hacia delante:</strong> 30–60 segundos, hasta 1–2 minutos con la experiencia.</li>
<li><strong>Posturas reparadoras:</strong> 3–5 minutos con apoyo completo.</li>
<li><strong>Relajación final (Savasana):</strong> 5–10 minutos.</li>
<li><strong>Secuencias fluidas:</strong> normalmente una respiración por movimiento.</li>
</ul>
[[triangle.jpg|Postura del triángulo: una postura de pie, 30–60 segundos por lado]]
<h2>Por qué importa el tiempo</h2>
<p>Los mantenimientos cortos desarrollan la conciencia y el control del cuerpo. Los más largos permiten que los músculos se relajen y se alarguen, y entrenan la paciencia y la respiración constante. Una buena sesión combina posturas activas más cortas, estiramientos pasivos más largos y un descanso final.</p>
<h2>Señales de que es hora de salir</h2>
<ul>
<li>Dolor agudo, punzante o ardiente, sobre todo en las articulaciones.</li>
<li>Entumecimiento u hormigueo.</li>
<li>Mareo o falta de aire.</li>
<li>Temblor que empeora y te hace perder el control de la postura.</li>
</ul>
<p>Una ligera tensión muscular o un suave temblor en las piernas es normal. El dolor agudo no.</p>
[[child.jpg|Postura del niño: una postura de descanso en la que puedes quedarte un minuto o más]]
<h2>Cómo mantener más tiempo con seguridad</h2>
<ul>
<li>Añade solo 5 segundos cada vez. Avanza despacio durante semanas, no días.</li>
<li>Cuenta respiraciones en lugar de segundos si mirar el reloj te tensa.</li>
<li>Usa apoyos, como bloques o una pared, para que la postura sea sostenible.</li>
<li>Mantén siempre ambos lados el mismo tiempo.</li>
<li>Sal de la postura tan despacio como entraste.</li>
</ul>
<h2>Ajusta el tiempo en la app</h2>
<p>En TonnYog cada ejercicio tiene un tiempo recomendado que puedes acortar o alargar de 5 en 5 segundos según tu nivel, con instrucciones habladas y una cuenta atrás que te avisan cuándo cambiar. Funciona sin conexión, así que puedes practicar en cualquier lugar.</p>
""",
}

POSTS_ES["improve-flexibility-in-30-days"] = {
 "title": "Cómo mejorar la flexibilidad en 30 días: un plan realista",
 "desc": "Un plan realista de 30 días para mejorar la flexibilidad: con qué frecuencia estirar, qué estiramientos funcionan mejor y cómo seguir tu progreso.",
 "body": """
<p>Treinta días no te convertirán en un contorsionista, pero son suficientes para sentirte claramente más suelto y crear un hábito duradero. La flexibilidad mejora con una práctica regular y paciente, no con estiramientos extremos.</p>
<h2>Los principios</h2>
<ul>
<li><strong>La frecuencia vence a la intensidad.</strong> Diez a quince minutos cinco días por semana es mejor que una sesión larga.</li>
<li><strong>Calienta.</strong> Unos minutos de movimiento ligero antes de estirar.</li>
<li><strong>Mantén, no rebotes.</strong> Permanece 30–60 segundos en cada estiramiento y respira despacio.</li>
<li><strong>Estira hasta la tensión, no hasta el dolor.</strong> Busca un tirón de leve a moderado.</li>
</ul>
<h2>Estiramientos básicos</h2>
<p><strong>Flexión hacia delante sentado</strong> para la parte posterior de las piernas y la columna.</p>
[[seatedfold.jpg|Flexión hacia delante sentado]]
<p><strong>Postura de la pirámide</strong> para los isquiotibiales.</p>
[[pyramid.jpg|Postura de la pirámide]]
<p><strong>Mariposa</strong> para la cara interna de los muslos y las caderas.</p>
[[butterfly.jpg|Postura de la mariposa]]
<p>Añade una estocada baja para los flexores de la cadera y un estiramiento de hombros si pasas mucho tiempo sentado.</p>
<h2>Los 30 días</h2>
<ul>
<li><strong>Semana 1:</strong> 10 minutos, cinco días. Aprende los estiramientos y fíjate en dónde estás tenso.</li>
<li><strong>Semana 2:</strong> 12–15 minutos. Añade una segunda ronda del estiramiento más difícil.</li>
<li><strong>Semana 3:</strong> 15 minutos. Mantén cada estiramiento un poco más.</li>
<li><strong>Semana 4:</strong> 15–20 minutos. Repite la prueba de la primera semana.</li>
</ul>
<h2>Sigue tu progreso</h2>
<p>El primer día anota hasta dónde llegas en una flexión hacia delante sentado y repite la prueba el día 30. Ver el progreso mantiene la motivación.</p>
""",
}

POSTS_ES["how-to-do-the-splits"] = {
 "title": "Cómo hacer los splits: un plan seguro paso a paso",
 "desc": "Un plan seguro para acercarte a los splits: calentamiento, mejores estiramientos, cuánto mantenerlos, con qué frecuencia practicar y qué errores evitar.",
 "body": """
<p>Los splits parecen impresionantes, pero no son un don reservado a unos pocos. Con una rutina segura y paciencia, la mayoría de las personas sanas pueden acercarse a ellos. Sé realista, eso sí: lleva semanas o meses, y el plazo depende de tu flexibilidad inicial, tu edad y tu constancia.</p>
<h2>Dos tipos de splits</h2>
<p>El <strong>split frontal</strong> (una pierna delante y otra detrás) requiere isquiotibiales y flexores de cadera flexibles. El <strong>split lateral</strong> (piernas a los lados) requiere la cara interna de los muslos abierta. Elige uno y entrénalo primero; los estiramientos se solapan un poco.</p>
[[straddle.jpg|El split lateral]]
<h2>Calienta primero</h2>
<p>Nunca estires músculos fríos. Dedica 5–10 minutos a caminar rápido en el sitio, balanceos de piernas, sentadillas suaves y estocadas hasta que notes calor. Un músculo caliente se estira más y con menos riesgo.</p>
<h2>Los mejores estiramientos</h2>
<ul>
<li><strong>Estocada baja.</strong> Abre los flexores de la cadera de la pierna trasera. Mantén las caderas alineadas.</li>
<li><strong>Postura de la pirámide.</strong> Una flexión hacia delante con la pierna delantera recta para los isquiotibiales.</li>
<li><strong>Medio split.</strong> Caderas hacia atrás sobre la rodilla trasera, pierna delantera recta, inclinándote suavemente hacia delante.</li>
<li><strong>Mariposa.</strong> Abre la cara interna de los muslos, útil para el split lateral.</li>
</ul>
[[lunge.jpg|Estocada baja para los flexores de la cadera]]
[[pyramid.jpg|Postura de la pirámide para los isquiotibiales]]
<h2>Cómo practicar</h2>
<ul>
<li>Entrena tres o cuatro veces por semana; da a los músculos un día de descanso entre sesiones intensas.</li>
<li>Mantén cada estiramiento de 30 a 60 segundos, respirando despacio. En cada exhalación puedes bajar un poco más.</li>
<li>Nunca rebotes. El rebote activa un reflejo protector y aumenta el riesgo de distensión.</li>
<li>Usa apoyos: bloques, cojines o una manta doblada bajo las manos o las caderas. El apoyo te permite relajarte, y los músculos relajados se alargan.</li>
<li>Haz ambos lados, aunque uno sea más flexible.</li>
</ul>
<h2>Errores comunes</h2>
<ul>
<li><strong>Forzar.</strong> El dolor significa parar. Busca una tensión fuerte pero tolerable.</li>
<li><strong>Torcer las caderas.</strong> En el split frontal mantén las caderas cuadradas y los dedos del pie trasero apuntando hacia abajo o bien girados, no rotados hacia fuera.</li>
<li><strong>Descuidar los flexores de la cadera.</strong> Muchos estiran solo los isquiotibiales y luego se preguntan por qué se estanca el progreso.</li>
<li><strong>Saltarse el descanso.</strong> La flexibilidad mejora durante la recuperación. Estirar en exceso irrita los músculos y frena el progreso.</li>
</ul>
<h2>Una plantilla semanal</h2>
<p>Día 1: estocada y pirámide. Día 2: descanso o un paseo. Día 3: medio split y mariposa. Día 4: descanso. Día 5: todos los estiramientos, un poco más largos. Fin de semana: movilidad suave. Anota la distancia entre tus caderas y el suelo para ver el progreso.</p>
<h2>Deja que una app lo planifique</h2>
<p>Puedes practicar muchas de las posturas anteriores en TonnYog.</p>
""",
}

POSTS_ES["middle-splits-step-by-step"] = {
 "title": "Split lateral: un plan paso a paso",
 "desc": "Cómo trabajar con seguridad hacia el split lateral: calentamiento, estiramientos clave, con qué frecuencia practicar y errores comunes.",
 "body": """
<p>El split lateral exige la cara interna de los muslos abierta y las caderas relajadas. El progreso lleva de semanas a meses y depende del punto de partida. Funciona un trabajo paciente y regular con respiración; forzar solo causa distensiones.</p>
<h2>Calienta</h2>
<p>Dedica 5–10 minutos a caminar rápido, balanceos de piernas y estocadas laterales hasta que notes calor. Nunca estires en frío.</p>
<h2>Estiramientos clave</h2>
<p><strong>Flexión hacia delante con las piernas abiertas.</strong> Pies separados, inclínate hacia delante desde las caderas con la columna larga.</p>
[[widefold.jpg|Flexión hacia delante con las piernas abiertas]]
<p><strong>Estocada lateral.</strong> Hunde el peso hacia un lado con la otra pierna recta, cambiando de lado.</p>
[[sidelunge.jpg|Estocada lateral]]
<p><strong>Postura de la rana.</strong> Una apertura profunda de la cara interna de los muslos; usa un cojín bajo las rodillas.</p>
[[frog.jpg|Postura de la rana]]
<p>Practica también la mariposa y la flexión hacia delante sentado con las piernas abiertas.</p>
<h2>Cómo practicar</h2>
<ul>
<li>Entrena 3–4 veces por semana; descansa entre sesiones.</li>
<li>Mantén cada estiramiento de 30 a 60 segundos.</li>
<li>Relaja las caderas y deja que la gravedad haga el trabajo.</li>
<li>No rebotes y para si sientes dolor agudo, sobre todo en la rodilla.</li>
</ul>
<h2>Errores comunes</h2>
<ul>
<li>Colocar los pies de forma que se tuerzan las rodillas; mantén las rodillas alineadas con los dedos de los pies.</li>
<li>Redondear la espalda en lugar de flexionar desde las caderas.</li>
<li>Tener prisa: un progreso de unos pocos centímetros al mes es normal.</li>
</ul>
""",
}

POSTS_ES["stretching-after-workout"] = {
 "title": "Estirar después de entrenar: qué, cuánto tiempo y por qué",
 "desc": "Cómo estirar después del ejercicio: qué músculos trabajar, cuánto mantener cada estiramiento y qué errores evitar.",
 "body": """
<p>Un estiramiento breve tras el entrenamiento ayuda al cuerpo a calmarse y mantiene las articulaciones móviles. No eliminará todas las agujetas, pero es una vuelta a la calma agradable y un buen hábito para la flexibilidad. Estira cuando los músculos están calientes, justo después de la sesión.</p>
<h2>Las reglas básicas</h2>
<ul>
<li>Dedica 5–10 minutos, centrándote en los músculos que acabas de usar.</li>
<li>Mantén cada estiramiento de 20 a 40 segundos sin rebotar.</li>
<li>Respira despacio y relájate más en el estiramiento con cada exhalación.</li>
<li>Estira hasta una tensión leve, nunca hasta el dolor.</li>
</ul>
<h2>Una vuelta a la calma sencilla</h2>
<p><strong>Estiramiento de cuádriceps.</strong> De pie, sujeta el pie detrás de ti y mantén las rodillas juntas. Usa la pared para equilibrarte.</p>
[[quadwall.jpg|Estiramiento de cuádriceps de pie junto a la pared]]
<p><strong>Estiramiento de gemelos.</strong> Presiona el talón hacia abajo con la pierna recta detrás, las manos en una pared.</p>
[[calfwall.jpg|Estiramiento de gemelos junto a la pared]]
<p><strong>Estiramiento de pecho.</strong> Abre los brazos por detrás de la espalda para soltar el pecho tras los ejercicios de empuje.</p>
[[chest.jpg|Estiramiento de pecho]]
<p><strong>Isquiotibiales y caderas.</strong> Una flexión hacia delante de pie o sentado y un estiramiento en «cuatro».</p>
<h2>Errores comunes</h2>
<ul>
<li>Saltarse la vuelta a la calma por las prisas. Incluso tres minutos ayudan.</li>
<li>Contener la respiración.</li>
<li>Estiramientos estáticos largos antes de un entrenamiento intenso o explosivo; haz movimientos dinámicos en su lugar.</li>
</ul>
""",
}

POSTS_ES["breathing-techniques-for-calm"] = {
 "title": "Técnicas de respiración para calmarte: 4 ejercicios sencillos",
 "desc": "Cuatro ejercicios de respiración fáciles para calmarte en pocos minutos: respiración abdominal, respiración cuadrada, exhalación prolongada y 4-7-8, con consejos para principiantes.",
 "body": """
<p>La respiración es la única función del cuerpo que funciona de forma automática pero que también podemos controlar. Respirar lenta y constantemente indica al sistema nervioso que estás a salvo, por eso los ejercicios de respiración se usan para relajarse, antes de dormir y en momentos de estrés. Aquí tienes cuatro técnicas sencillas que puedes probar hoy.</p>
<h2>Lo básico</h2>
<ul>
<li>Siéntate cómodamente con la espalda recta o túmbate.</li>
<li>Respira por la nariz salvo que la técnica indique otra cosa.</li>
<li>Nunca te esfuerces. La respiración debe sentirse fácil y silenciosa.</li>
<li>Cinco minutos bastan. Las sesiones cortas y regulares funcionan mejor que una larga.</li>
</ul>
[[butterfly.jpg|Una postura sentada cómoda para practicar la respiración]]
<h2>1. Respiración abdominal (diafragmática)</h2>
<p>Coloca una mano en el pecho y otra en el abdomen. Inhala despacio por la nariz de modo que el abdomen se eleve más que el pecho; exhala despacio y deja que el abdomen descienda. Continúa de tres a cinco minutos. Es la base de todas las demás técnicas.</p>
<h2>2. Respiración cuadrada</h2>
<p>Inhala contando 4, retén 4, exhala 4, retén 4 y repite. El ritmo uniforme centra la atención y es popular para mantener la calma bajo presión. Si cuatro tiempos se te hacen largos, empieza con tres.</p>
<h2>3. Exhalación prolongada</h2>
<p>Inhala contando 4 y exhala contando 6 u 8. Una exhalación más larga tiende a relajar, así que esta técnica es una buena opción cuando te sientes tenso o te cuesta dormir.</p>
<h2>4. La respiración 4-7-8</h2>
<p>Inhala en silencio por la nariz contando 4, retén 7 y exhala despacio por la boca contando 8. Empieza con solo cuatro ciclos. Las retenciones pueden resultar intensas, así que no fuerces.</p>
<h2>Consejos para principiantes</h2>
<ul>
<li>Practica a la misma hora cada día, por ejemplo al despertar o antes de dormir.</li>
<li>Si te sientes mareado o incómodo, vuelve a la respiración normal.</li>
<li>Mantén los hombros y la mandíbula relajados.</li>
<li>Si contar te distrae, usa una guía visual o sonora.</li>
</ul>
[[relax.jpg|Tumbarse es otra postura cómoda para practicar la respiración]]
<h2>Respiración guiada en las apps</h2>
<p>TonnYog incluye un círculo de respiración guiada con un ritmo uniforme (4 segundos para inhalar, 4 para exhalar) que puedes activar durante la práctica.</p>
""",
}

POSTS_ES["guided-breathing-circle-explained"] = {
 "title": "Qué es un círculo de respiración guiada y por qué funciona",
 "desc": "Un círculo de respiración guiada es un marcador visual para respirar despacio. Descubre cómo funciona, cómo usarlo y a quién ayuda.",
 "body": """
<p>Un círculo de respiración guiada es una herramienta sencilla: un círculo crece mientras inhalas y se encoge mientras exhalas. Al seguirlo, respiras a un ritmo uniforme y lento sin tener que contar ni mirar el reloj.</p>
<h2>Por qué ayuda una guía visual</h2>
<ul>
<li>Quita la cuenta de la mente, lo que resulta más fácil para los principiantes.</li>
<li>Mantiene el ritmo constante cuando estás distraído o cansado.</li>
<li>Hace que la práctica de la respiración sea menos abstracta y más agradable.</li>
</ul>
<h2>Cómo usarlo</h2>
<ol>
<li>Siéntate o túmbate cómodamente y relaja los hombros.</li>
<li>Inhala por la nariz mientras el círculo se expande.</li>
<li>Exhala despacio mientras se encoge.</li>
<li>Continúa de tres a cinco minutos y observa cómo se siente el cuerpo.</li>
</ol>
[[twist.jpg|Una postura sentada tranquila para practicar la respiración]]
<h2>Para quién es</h2>
<p>Para cualquiera que quiera respirar con más calma: principiantes, personas a quienes contar les distrae y quienes quieren relajarse durante o después del ejercicio. Si el ritmo te resulta demasiado rápido o demasiado lento, puedes acortarlo o alargarlo.</p>
<h2>Pruébalo en una app</h2>
<p>En TonnYog puedes activar una guía de respiración durante la práctica: un ritmo uniforme de cuatro segundos para inhalar y cuatro para exhalar, acompañado de sonido.</p>
""",
}

POSTS_ES["reduce-stress-in-3-minutes-breathing"] = {
 "title": "Cómo reducir el estrés en 3 minutos: respiración en el trabajo",
 "desc": "Una pausa de respiración de 3 minutos en tu escritorio para reducir el estrés: qué hacer, cómo funciona y cuándo repetirla.",
 "body": """
<p>Cuando el estrés se dispara en mitad de la jornada, no necesitas una sala tranquila ni una esterilla. Una pausa de respiración de tres minutos en tu escritorio puede ayudarte a reiniciarte. Aquí tienes una rutina sencilla.</p>
<h2>El reinicio de 3 minutos</h2>
<ol>
<li><strong>Siéntate erguido (30 segundos).</strong> Pies en el suelo, hombros relajados, manos sobre los muslos.</li>
<li><strong>Ralentiza la respiración (2 minutos).</strong> Inhala por la nariz contando cuatro, exhala por la nariz o con los labios fruncidos contando seis. Que sea fácil y silencioso.</li>
<li><strong>Escanea y suelta (30 segundos).</strong> Fíjate en la mandíbula, los hombros y las manos y deja que se ablanden.</li>
</ol>
<p>Una exhalación más larga tiende a calmar el cuerpo, por eso es el centro de esta rutina.</p>
<h2>Añade un estiramiento</h2>
<p>Si puedes ponerte de pie, haz una flexión suave hacia delante durante diez respiraciones, con las rodillas relajadas. Libera el cuello y la espalda tras estar sentado.</p>
[[fold.jpg|Una flexión hacia delante de pie para un reinicio rápido]]
<p>Una torsión sentada también ayuda a abrir el pecho y la espalda.</p>
[[twist.jpg|Una torsión sentada]]
<h2>Cuándo repetirlo</h2>
<ul>
<li>Antes de una reunión o de una conversación difícil.</li>
<li>Después de un correo o una llamada estresantes.</li>
<li>Cada un par de horas como hábito.</li>
</ul>
<p>Si los ejercicios de respiración te marean o te producen ansiedad, vuelve a la respiración normal. El enfoque es una práctica calmante, no un tratamiento médico.</p>
""",
}

POSTS_ES["breathing-exercises-before-sleep"] = {
 "title": "Respirar antes de dormir: técnicas que ayudan a relajarte",
 "desc": "Técnicas de respiración sencillas para la noche: cómo bajar el ritmo, relajar el cuerpo y prepararte para dormir, con una rutina corta para seguir.",
 "body": """
<p>Si por la noche tu mente no deja de dar vueltas, la respiración lenta puede ayudar al cuerpo a pasar del modo alerta al modo descanso. Estas técnicas llevan solo unos minutos y no necesitan más que una cama.</p>
<h2>Prepárate</h2>
<ul>
<li>Túmbate boca arriba con una almohada bajo la cabeza, o de lado si te resulta más cómodo.</li>
<li>Baja la luz y deja el teléfono a un lado.</li>
<li>Deja que los hombros, la mandíbula y las manos se ablanden.</li>
</ul>
[[relax.jpg|Tumbado en una posición relajada]]
<h2>Tres técnicas</h2>
<p><strong>Exhalación prolongada.</strong> Inhala contando cuatro, exhala contando de seis a ocho. Repite de tres a cinco minutos.</p>
<p><strong>Respiración abdominal.</strong> Coloca una mano en el abdomen y respira de modo que la mano suba al inhalar y baje al exhalar.</p>
<p><strong>Respiración 4-7-8.</strong> Inhala contando cuatro, retén siete, exhala ocho. Empieza con cuatro ciclos y no fuerces.</p>
<h2>Una rutina nocturna fácil</h2>
<ol>
<li>Pon los pies en alto en la pared o sobre almohadas durante dos minutos.</li>
<li>Haz cinco minutos de exhalación prolongada.</li>
<li>Deja de contar y limítate a sentir cómo el cuerpo se vuelve más pesado.</li>
</ol>
[[legsup.jpg|Piernas en la pared, una postura de descanso antes de dormir]]
<h2>Si el sueño no llega</h2>
<p>No luches contra ello. Mantén la respiración lenta y relajada; el descanso en sí es útil. Si los problemas de sueño duran semanas, habla con un médico.</p>
""",
}

POSTS_ES["meditation-for-beginners-5-minutes"] = {
 "title": "Meditación para principiantes: cómo empezar en 5 minutos",
 "desc": "Una guía sencilla para empezar a meditar: cómo sentarte, en qué centrarte, cuánto practicar y qué hacer cuando la mente divaga.",
 "body": """
<p>Meditar es simplemente entrenar la atención. No necesitas vaciar la mente ni sentarte una hora. Cinco minutos al día son un buen comienzo, y la habilidad crece con la práctica regular.</p>
<h2>Cómo empezar</h2>
<ol>
<li><strong>Busca un lugar tranquilo</strong> y siéntate cómodamente en una silla o un cojín con la espalda recta.</li>
<li><strong>Programa un temporizador</strong> de cinco minutos para no mirar el reloj.</li>
<li><strong>Cierra los ojos</strong> o suaviza la mirada.</li>
<li><strong>Sigue la respiración.</strong> Observa el aire que entra y sale, o cómo sube y baja el abdomen.</li>
<li><strong>Cuando la mente divague,</strong> y lo hará, vuelve con calma a la respiración. Ese regreso es la práctica, no un fracaso.</li>
</ol>
[[halflotus.jpg|Una postura sentada para meditar]]
<h2>Preguntas comunes</h2>
<ul>
<li><strong>¿Necesito cruzar las piernas?</strong> No. Una silla está bien.</li>
<li><strong>¿Y si me duermo?</strong> Prueba a otra hora del día o siéntate más erguido.</li>
<li><strong>¿Cuándo notaré algo?</strong> Algunas personas se sienten más tranquilas de inmediato; en otras el efecto aparece tras semanas. Practica sin expectativas.</li>
</ul>
<h2>Crea el hábito</h2>
<ul>
<li>Elige una hora fija, como al despertar.</li>
<li>Empieza con cinco minutos y añade un minuto por semana.</li>
<li>Usa una guía con una campana suave si el silencio te resulta difícil.</li>
</ul>
""",
}
