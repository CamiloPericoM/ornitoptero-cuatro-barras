# Bitácora

Cómo se desarrolló el ornitóptero, qué problemas aparecieron y por qué cambió el diseño. Las fechas salen de los archivos y registros del proyecto. Lo que no quedó documentado aparece como **sin registro**.

## 1. Revisión de referencias
**5 de noviembre de 2026**

- **Qué se hizo:** se compararon seis ornitópteros con mecanismos de barras: USGull, SmartBird, Srigrarom y Chan, Ryu et al., Phoenix y Żbikowski et al.
- **Decisión:** partir del prototipo impreso de Srigrarom y Chan, porque era pequeño y había volado con radio control. Su manivela se cambió por un cuatro barras en cada ala.

## 2. Primer diseño CAD (Fase 4)
**5 de noviembre de 2026**

- **Qué se hizo:** un modelo paramétrico en Python con CadQuery: manivela de 10 mm, 72° de aleteo, 600 mm de envergadura y motor N20.
- **Verificación:** sin interferencias en 24 posiciones del ciclo, según el informe de esa fase.
- **Resultado:** no fue el diseño que se construyó. El motivo del cambio quedó sin registro.

<img src="imagenes/proceso/fase4_conjunto.png" width="450" alt="Conjunto de la Fase 4">

## 3. Versión 1 en Fusion 360
**5 al 11 de noviembre de 2026**

- **Qué se buscaba:** un ornitóptero liviano, de unos 76 g estimados, para vuelo libre sin radio control.
- **Qué se hizo:** alas de bambú y ripstop, motor coreless, reducción de 80:1, pila 14500 y un temporizador con capacitor para apagar el motor. También se hicieron la animación y los planos.
- **Problema:** los engranajes de módulo 0,5 no se podían imprimir bien con una boquilla de 0,4 mm.
- **Otros problemas:** el modelo no tenía juntas para simular el movimiento y todos los materiales figuraban como acero, lo que daba una masa irreal de 703 g. Una revisión posterior anotó 15 interferencias; la revisión inicial solo había señalado contactos previstos.
- **Decisión:** rediseñar pensando primero en la fabricación.

| Vista general | Tren de engranajes | Aleteo |
|:---:|:---:|:---:|
| <img src="imagenes/proceso/version1_vista_general.png" width="270" alt="Versión 1"> | <img src="imagenes/proceso/version1_tren_engranajes.png" width="270" alt="Engranajes de la versión 1"> | <img src="imagenes/proceso/version1_aleteo.gif" width="270" alt="Animación de la versión 1"> |

## 4. Rediseño en FreeCAD
**15 y 16 de diciembre de 2026**

- **Motor:** se pasó a un motorreductor TT, que ya trae la reducción. Solo quedaron dos engranajes iguales de módulo 1.
- **Mecanismo:** se escaló a 9 / 63,87 / 19,5 / 65,52 mm y conservó los 55° de carrera.
- **Manivelas por fuera de la tapa:** la biela pasa sobre el centro del engranaje y chocaría con un eje que llegara hasta allí.
- **Impresión sin soportes:** la bancada se dividió en placa y base, y el larguero tomó perfil de gota.

<img src="imagenes/proceso/preparacion_impresion.png" width="450" alt="Placas preparadas para imprimir">

### Problema: la cola pesaba demasiado
El primer cálculo dio 288 g y el centro de gravedad al 74 % de la cuerda de la raíz, demasiado atrás.

**Solución:** la cola bajó de 45 a 18 g, se eliminó el tercer tramo del fuselaje, el módulo se corrió 60 mm hacia atrás y la batería quedó delante. El modelo pasó a unos 258 g, con el centro de gravedad cerca del 28 %.

Una revisión posterior del CAD estimó de 182 a 251 g según el relleno. Ninguna de estas masas se comprobó con balanza.

## 5. Verificación
**17 de diciembre de 2026**

- El ciclo completo se revisó en el CAD, sin choques aparte de los ajustes a presión previstos.
- El cálculo y la simulación en GeoGebra coincidieron: 55° de carrera y ángulo de transmisión entre 59,5° y 116°.

| GeoGebra, alas arriba | GeoGebra, alas abajo |
|:---:|:---:|
| <img src="imagenes/geogebra_alas_arriba.png" width="380" alt="Simulación con las alas arriba"> | <img src="imagenes/geogebra_alas_abajo.png" width="380" alt="Simulación con las alas abajo"> |

- **Advertencia encontrada:** el motor TT es de 3 a 6 V y no debe conectarse directo a una batería 2S.

## 6. Construcción, prueba y entrega
**Hasta el 18 de diciembre de 2026**

- Se imprimieron todas las piezas, incluidos ejes y pasadores. La mayoría de las uniones se hicieron con tornillos y la tela se cosió a la estructura.
- Se grabaron dos videos cortos del prototipo sostenido a mano.
- Se presentó en el aula y se entregó el informe final.
- **Sin registro:** valores medidos de amplitud, frecuencia y masa.

### Problema: ajustes algo inexactos
La impresión dejaba un cordón sobre las piezas que alteraba un poco las medidas.

**Solución:** se desbastó con un mototool y las piezas encajaron bien. No hubo otros problemas al imprimir ni al armar.

### Problema: la batería no movía las alas
Con la batería prevista, el motor no tuvo fuerza suficiente para mover unas alas de ese tamaño.

**Solución para la prueba:** se alimentó directamente con una fuente de 12 V y así sí las movió. Ese voltaje supera los 3 a 6 V nominales del motor, por lo que el accionamiento con batería quedó pendiente.

<img src="imagenes/prototipo_capturas_video.jpg" width="600" alt="Capturas de los videos del prototipo">

## Lo aprendido

- Diseñar desde el inicio para la impresora disponible evita rehacer el mecanismo.
- Un motor ya reducido simplificó la transmisión, a cambio de más masa.
- La cinemática puede ser correcta y aun así faltar par: hay que calcular la carga de las alas antes de elegir motor y batería.
- Poco peso en la cola mueve mucho el centro de gravedad.
- Conviene medir el prototipo antes de entregarlo, para poder compararlo con la simulación.
