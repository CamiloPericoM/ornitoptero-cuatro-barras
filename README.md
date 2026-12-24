# Ornitóptero con mecanismo de cuatro barras

Ave mecánica de unos 90 cm de envergadura, impresa en 3D, que mueve las dos alas en espejo con un solo motor y dos mecanismos manivela-balancín.

| Prototipo construido | Diseño final en FreeCAD |
|:---:|:---:|
| <img src="imagenes/prototipo.jpg" height="380" alt="Prototipo sostenido a mano"> | <img src="imagenes/ornitoptero_completo.png" height="380" alt="Modelo completo en FreeCAD"> |

> [!WARNING]
> **Este proyecto puede estar incompleto.** Es un trabajo académico: revise a fondo los planos, el código, las conexiones y las piezas antes de usarlo o construirlo.

**Estado:** prototipo construido, presentado y entregado el 18 de diciembre de 2026. El motor movió las alas alimentado con una fuente de 12 V; con la batería prevista no tuvo fuerza suficiente. Es un demostrador del mecanismo de aleteo, no un modelo que vuele.

## Objetivo

Convertir el giro continuo de un motor en un aleteo simétrico de amplitud fija, con piezas de bajo costo que se puedan fabricar en una impresora 3D.

## Cómo funciona

```mermaid
flowchart LR
    M[Motorreductor TT] --> E1[Engranaje 30T]
    E1 --> E2[Engranaje 30T<br>giro contrario]
    E1 --> C1[Manivela izquierda] --> B1[Biela] --> R1[Balancín] --> A1[Ala izquierda]
    E2 --> C2[Manivela derecha] --> B2[Biela] --> R2[Balancín] --> A2[Ala derecha]
```

Los dos engranajes son iguales y giran en sentido contrario, por eso las alas suben y bajan a la vez. Un hilo une la raíz de cada ala con el fuselaje para que el ala se tuerza al aletear.

| Módulo del mecanismo | Esquema de las cuatro barras |
|:---:|:---:|
| <img src="imagenes/vista_modulo_frente.png" height="260" alt="Módulo del mecanismo"> | <img src="imagenes/esquema_cuatro_barras.png" height="260" alt="Esquema del mecanismo de cuatro barras"> |

## Datos del diseño final

| Parámetro | Valor | Origen |
|---|---|---|
| Manivela / biela / balancín / bancada | 9 / 63,87 / 19,5 / 65,52 mm | Diseño |
| Condición de Grashof | 74,52 ≤ 83,37 mm, cumple | Cálculo |
| Carrera del ala | 55° (+24,6° / −30,4°) | Simulación |
| Ángulo de transmisión | 59,5° a 116,0° | Simulación |
| Frecuencia de aleteo | ≈ 3,3 Hz, suponiendo el motor a 200 rpm | Estimación |
| Envergadura | 898 mm | CAD |
| Área alar | ≈ 0,097 m² | CAD |
| Masa | 182 a 251 g según el relleno | Estimación |
| Costo | ≈ 102 000 COP | Estimación |

El cálculo en Python, la simulación en GeoGebra y la animación en CAD dan la misma carrera. La amplitud, la frecuencia y la masa reales del prototipo no quedaron registradas.

<img src="imagenes/curvas_ala_y_transmision.png" width="700" alt="Ángulo del ala y ángulo de transmisión en una vuelta">

## Contenido

| Carpeta | Qué hay |
|---|---|
| [`mecanica/cad`](mecanica/cad) | Modelo final editable (FreeCAD) y STEP |
| [`mecanica/stl`](mecanica/stl) | Las 53 piezas y moldes de la versión final. `_PTG` indica PETG; el resto es PLA |
| [`mecanica/Lista_piezas_tornillos.txt`](mecanica/Lista_piezas_tornillos.txt) | Tornillería y orden de armado |
| [`simulacion`](simulacion) | Cinemática en Python, resultados y comandos de GeoGebra |
| [`docs`](docs) | Manual de armado e informe final |
| [`BITACORA.md`](BITACORA.md) | Cómo se llegó a este diseño |

## Cómo reproducirlo

1. Imprimir los STL. Están orientados para no usar soportes.
2. Seguir el [manual de armado](docs/Manual_armado_ornitoptero.pdf), teniendo en cuenta el paso 3.
3. Repasar con una herramienta rotativa el cordón que deja la impresión en las zonas de ajuste.
4. Alimentar el motor. El TT es de 3 a 6 V nominales, pero este prototipo solo movió las alas con una fuente de 12 V. Ese voltaje supera el nominal y puede dañar el motor: sirve para pruebas cortas, no como solución definitiva.

<img src="imagenes/secuencia_armado.png" width="700" alt="Secuencia de armado">

Para repetir el cálculo del mecanismo, que solo requiere Python 3:

```bash
cd simulacion
python cinematica_4barras.py
```

El script compara la versión 1 con la final (`v2`) y genera un CSV de cada una.

## Limitaciones y mejoras

- **Accionamiento insuficiente:** hace falta un motor con más par, o alas más livianas, para funcionar con batería y dentro del voltaje nominal.
- La carga alar estimada es de 1,9 a 2,6 kg/m², frente a 0,5 a 1 kg/m² habituales en ornitópteros pequeños. Para buscar el vuelo habría que reducir masa o ampliar las alas.
- Falta medir la amplitud, la frecuencia y la masa del prototipo.
- Las uniones entre el mecanismo y las alas son el punto que más conviene reforzar.

## Créditos

Proyecto de **Diseño de Elementos de Máquinas**, Ingeniería Mecatrónica, Universidad de Pamplona. Semillero de Agro-Ingenio, Grupo LoGos.

- **Diseño, impresión y armado:** Juan Camilo Perico Mogollón
- **Informe y simulación en GeoGebra:** mis dos compañeros de grupo
- **Diseño de referencia:** S. Srigrarom y W.-L. Chan, "Ornithopter type flapping wings for autonomous micro air vehicles", *Aerospace*, 2015. [doi:10.3390/aerospace2020235](https://doi.org/10.3390/aerospace2020235)

Las demás referencias están en el [informe final](docs/Informe_final_sin_datos_personales.pdf). El informe menciona ejes y pasadores de acero, pero en el prototipo se imprimieron.

**Uso de IA:** se utilizó Claude (Anthropic) como apoyo en el diseño, los cálculos y la documentación.

## Licencia

[MIT](LICENSE). No cubre los modelos de componentes comerciales incluidos en el CAD ni las obras citadas en el informe, que pertenecen a sus autores.
