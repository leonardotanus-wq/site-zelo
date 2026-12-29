# -*- coding: utf-8 -*-
"""Versão em espanhol do site (pasta site/es/): início, catálogo, quatro produtos e contato.
É chamado pelo build.py, que passa o próprio módulo (B) para reaproveitar os blocos e os dados.
Os textos são traduções das páginas em português: as mesmas regras de texto da Zelo valem aqui
("aproximadamente 1 segundo", sem percentuais de ganho, sem preço, só números que estão no site).
Fotos, vídeos e documentos são os mesmos das páginas em português."""
import json, os
from idiomas import ALT_PT, hreflang, url

TEL = "+55 31 2127-3310"
WA = "+55 31 97301-4947"
COM = "+55 31 99883-4558"

# ---------- textos dos produtos ----------
ES = {}
ES["smart-gate"] = dict(
    slug="smart-gate", pt="smart-gate", name="Zelo Smart Gate", tipo="Portón rápido", segs="Condominios · Comercio",
    title="Zelo Smart Gate: portón rápido para garaje",
    h1="Portón de garaje que abre y cierra en aproximadamente 1 segundo.",
    lead="Diseñado para grandes flujos de vehículos en garajes y estacionamientos.",
    desc="Portón rápido para garajes y estacionamientos de edificios residenciales y comerciales. Ciclo completo en aproximadamente 1 segundo.",
    media={"video": ("zsg-yachthouse.mp4", "zsg-yachthouse-poster.jpg", "Zelo Smart Gate en operación en el garaje del Yachthouse, en Balneário Camboriú, Brasil"),
           "imgs": [("zsg-portaria.jpg", "Zelo Smart Gate instalado en la entrada de vehículos", "")]},
    flow=["Se abre el portón de acero", "Se abre el Zelo Smart Gate", "Pasa el vehículo", "El Zelo Smart Gate cierra en ~1 s", "Se cierra el portón de acero"],
    intro=dict(k="Seguridad a alta velocidad", h="Diseñado para grandes flujos de vehículos. Abre y cierra en aproximadamente 1 segundo.",
               ps=["El Zelo Smart Gate soporta grandes flujos de vehículos en garajes y estacionamientos de edificios residenciales y comerciales, y actúa de forma preventiva contra las intrusiones más comunes en los centros urbanos.",
                   "Estructura de acero, autoportante e independiente de cualquier otro sistema de portón existente. La malla puede ser de polímeros, reforzada con correas de alta resistencia, o de cables de acero, y el sistema es totalmente automatizable: lectura facial, control remoto o sensores de presencia."]),
    stats=dict(h="Rápido, liviano y con cierre total del paso.", img="zsg-condominio.jpg", alt="Vehículo pasando por el Zelo Smart Gate en el garaje de un edificio residencial",
               items=[("~1", "s", "Ciclo de apertura y cierre"), ("3", "m/s", "Velocidad de operación de la malla, hasta"), ("100", "%", "Cierre total del paso")],
               note="Diseñado para muchos accionamientos por día, con eficiencia superior a la de las barreras vehiculares y cierre total del paso. Equipo desarrollado y patentado por Zelo Equipamentos."),
    reasons=dict(h="Seis razones para elegir el Smart Gate.", items=[
        ("Aproximadamente 1 segundo", "Ciclo de apertura y cierre en aproximadamente 1 segundo, según el tamaño del portón, a hasta 3 m/s. Diseñado para muchos accionamientos por día."),
        ("Efecto antiintrusión", "Actúa de forma preventiva contra las intrusiones urbanas más comunes, con cierre total del paso, superior al de las barreras vehiculares."),
        ("Malla liviana y segura", "En caso de accidente, la malla liviana causa daños mucho menores al vehículo que las barreras o los portones de acero convencionales."),
        ("Diseño compacto", "Estructura reducida que cabe en cualquier garaje y se integra a la fachada sin comprometer el espacio útil de circulación."),
        ("Instalación independiente", "Estructura propia de acero, autoportante e independiente de cualquier otro sistema de portón existente. Fácil de instalar."),
        ("Totalmente automatizable", "Se integra con lectura facial, control remoto, sensores de presencia, lazo inductivo y botonera, de forma local o remota.")]),
    parts=dict(h="Simple, robusto e inteligente.", img="zsg-anatomia.jpg", alt="Zelo Smart Gate con ocho componentes numerados", items=[
        ("Motor", "Accionamiento electromecánico"), ("Polea motriz", "Transmisión del movimiento"), ("Soporte de extremo", "Soporte del eje superior"),
        ("Eje superior", "Estructura de sustentación"), ("Columna de acero", "Sección 7 × 15 cm"), ("Riel de aluminio", "Deslizamiento de baja fricción"),
        ("Zapata", "Base 15 × 23 cm · fijación"), ("Malla", "Polímeros con correas de alta resistencia, o cable de acero")]),
    opts=dict(k="Mallas y colores", h="Dos tipos de malla. Resistencia a medida.",
              cards=[("zsg-tela-polimeros.jpg", "Malla de polímeros con una cinta métrica que muestra la trama", "Malla de polímeros", "Trama 4 × 4 mm",
                      "Reforzada con correas de alta resistencia. Liviana y con elevada resistencia mecánica. Ideal para alto flujo residencial, con daño mínimo en caso de error de operación."),
                     ("tela-cabo-aco.jpg", "Detalle de la malla de cables de acero", "Malla de cables de acero", "Máxima resistencia",
                      "Resistencia superior al corte con cuchillas y a los impactos. Indicada donde la barrera física y el efecto disuasivo son la prioridad.")],
              lists=[("Texturas de pintura", ["Lisa", "Microtexturizada", "Texturizada"], "Pintura electrostática.")],
              colors=("Colores de la estructura", ["Negro", "Blanco", "Gris", "Gris claro", "Azul 5013", "Azul 5010", "Verde", "Beige", "Amarillo", "Marrón", "Rojo", "Plata"],
                      "Negro y blanco son los colores estándar.")),
    apps=["Condominios", "Residencias", "Empresas y comercios", "Estacionamientos", "Instituciones educativas"],
    cmp=dict(h="El Smart Gate frente a las alternativas.", cols=["Smart Gate", "Barrera vehicular", "Portón de acero"],
             rows=["Velocidad", "Eficiencia (accionamientos por hora)", "Liviandad", "Resistencia al corte con cuchillas (malla de cable de acero)",
                   "Efecto disuasivo (antiintrusión)", "Bajo daño al vehículo en caso de error", "Bajo ruido al abrir y cerrar"],
             note="●●● desempeño superior · evaluación comparativa entre sistemas de control de acceso vehicular."),
    spec=[("Operación", [("Velocidad", "hasta 3,0 m/s"), ("Ciclo abre + cierra", "aprox. 1 s, según el tamaño del portón"), ("Cierre del paso", "total (100%)")]),
          ("Malla y acabado", [("Malla, opción 1", "polímeros 4 × 4 mm, reforzada con correas de alta resistencia"), ("Malla, opción 2", "cables de acero"), ("Texturas", "lisa · micro · texturizada"), ("Pintura", "electrostática")]),
          ("Estructura", [("Material", "acero · autoportante"), ("Columna", "7 × 15 cm"), ("Zapata", "15 × 23 cm"), ("Riel", "aluminio")]),
          ("Motor", [("Potencia", "3/4 CV"), ("Tipo · tensión", "monofásico · 220 V"), ("Corriente de arranque", "9,5 a 13,5 A"), ("Corriente nominal", "2,5 a 3,5 A")]),
          ("Automatización (no incluida)", [("Accionamiento", "facial · remoto · sensores"), ("También", "lazo inductivo · botonera"), ("Patente", "Zelo Equipamentos")])],
    band=("Ingeniería e I+D propios", "Dimensiones según proyecto. Sin límite de vano."),
    downloads=["Ficha técnica", "Manual de instalación", "Diagrama eléctrico", "Certificado de garantía"],
    gallery=[("zsg-predio.jpg", "Smart Gate en la entrada de un edificio residencial", "Edificio residencial"),
             ("zsg-galpao.jpg", "Smart Gate montado en la nave de la fábrica", "Equipo completo"),
             ("zsg-carro.jpg", "Vehículo visto a través de la malla del Smart Gate", "Malla de polímeros")],
    faq=[("¿Qué es el Zelo Smart Gate y quién lo fabrica?",
          "Es un portón rápido para garajes y estacionamientos, con ciclo de apertura y cierre en aproximadamente 1 segundo. Lo desarrolla y fabrica Zelo Equipamentos, en Betim, Minas Gerais, Brasil."),
         ("¿Vale la pena un portón rápido de garaje para un condominio?",
          "Vale la pena cuando el garaje tiene mucho movimiento o cuando el portón de acero queda abierto demasiado tiempo en cada paso. El Zelo Smart Gate cierra el vano completo en aproximadamente 1 segundo y fue diseñado para muchos accionamientos por día."),
         ("¿Cuál es la diferencia entre el Zelo Smart Gate y una barrera vehicular?",
          "La barrera ordena el flujo, pero no cierra el paso. La malla del Zelo Smart Gate cierra el vano completo, con eficiencia superior a la de las barreras."),
         ("¿De qué material es la malla?",
          "Es una malla de polímeros reforzada con correas de alta resistencia: tereftalato de polietileno con revestimiento de PVC y correas de PVC de 5 mm en las franjas horizontales y en los extremos, además de resortes de tracción que garantizan tensión y estabilidad continuas. También existe la opción de malla de cables de acero."),
         ("¿Qué hace que el equipo abra y cierre?",
          "Se puede instalar cualquier tipo de automatización: del control remoto al lector facial para abrir, y sensores, fotocélulas o lazo inductivo para cerrar. La automatización siempre se define entre el distribuidor y el cliente final."),
         ("¿De qué material es la estructura?", "Acero al carbono, con pintura electrostática de poliéster."),
         ("¿El Zelo Smart Gate depende de un portón principal?", "No. Es 100% independiente de cualquier otro sistema. Tiene estructura, motor, mecanismos y central de control propios."),
         ("¿Se puede instalar junto a cualquier tipo de portón, incluso basculante?",
          "Sí, en todos los casos. Con portones basculantes, depende del espacio disponible para la instalación. También puede instalarse solo."),
         ("¿Qué pasa si cierra sobre un vehículo o una persona?",
          "Eso solo ocurriría por mal uso. Aun así, no habría ningún daño considerable: la malla es extremadamente liviana, y por eso puede ser extremadamente rápida."),
         ("¿Necesita mantenimiento?", "Sí, según el flujo del lugar. Las recomendaciones y el certificado de garantía están en el manual del equipo, en el área de descargas."),
         ("¿Cuántas aperturas puede hacer por día?", "Las recomendaciones están en el manual del equipo y en el certificado de garantía, en el área de descargas.")],
)

ES["puertas-rapidas-industriales"] = dict(
    slug="puertas-rapidas-industriales", pt="portas-rapidas-industriais", name="Puertas Rápidas Industriales", tipo="Puertas rápidas · Sistema Smart Gate", segs="Industria",
    title="Puertas rápidas industriales para muelles de carga y naves",
    h1="Puerta rápida industrial para muelles de carga y naves, hasta 4 m/s.",
    lead="Para muelles de carga, naves y áreas de producción en operación severa 24/7. Robustez, mecánica pura y conformidad con la norma brasileña NR-12.",
    desc="Puertas rápidas industriales para operación severa 24/7, con hasta 4,0 m/s, más de 1.000.000 de ciclos y conformidad con la norma brasileña NR-12.",
    media={"video": ("dsm-instalacao.mp4", "dsm-instalacao-poster.jpg", "Instalación de una puerta rápida Zelo en dsm-firmenich, en el Puerto de Pecém, Brasil"),
           "video2": ("ind-porta-pvc.mp4", "ind-porta-pvc-poster.jpg", "Puerta rápida Zelo con cierre de lona de PVC abriendo y cerrando"), "imgs": []},
    intro=dict(k="Operación severa 24/7", h="Diseñada bajo el concepto de robustez y mecánica pura.",
               ps=["Las Puertas Rápidas Industriales con sistema Smart Gate están diseñadas para operación severa 24/7. A diferencia de las puertas automáticas convencionales, que dependen de electrónica sensible, el sistema fue diseñado bajo el concepto de robustez y mecánica pura, en total conformidad con la NR-12, la norma brasileña de seguridad en máquinas y equipos.",
                   "No trabajamos con límite de dimensiones: diseñamos los equipos para el vano que su logística requiera."]),
    stats=dict(h="Los beneficios de nuestras puertas rápidas.", img="ind-hero.jpg", alt="Puertas rápidas Zelo instaladas en un área industrial",
               items=[("4,0", "m/s", "Velocidad de apertura y cierre"), ("1.000.000", "+", "Ciclos de diseño"), ("30.000", "ciclos", "Intervalo entre mantenimientos")],
               note="Diseñada para operación continua, con bajo mantenimiento y alta disponibilidad."),
    reasons=dict(h="Diferenciales técnicos y operativos.", items=[
        ("Mecánica simplificada", "Autoportante, electromecánica y robusta. Se integra con cualquier automatización y tiene la opción de poca o ninguna electrónica en el sistema motriz, lo que elimina diversas fallas electrónicas."),
        ("Autonomía de mantenimiento", "El propio equipo de mantenimiento de la planta es capaz de instalar y mantener el equipo. Ofrecemos capacitación técnica para la independencia total de la planta."),
        ("Disponibilidad total (non-stop)", "Funciona con polvo, sol, lluvia, en ambientes húmedos o secos. El equipo no se detiene."),
        ("Arquitectura Smart Fold", "Correas sincronizadas en las columnas hacen que la malla suba y baje sin depender de la gravedad ni del ángulo de instalación. La malla se pliega en lugar de enrollarse."),
        ("Motorización industrial", "Motores WEG de 4 polos con freno electromagnético: par constante, mejor disipación de calor y frenado inmediato en todos los accionamientos."),
        ("Materiales nobles", "Componentes estructurales de aluminio y acero inoxidable, con inmunidad total a la oxidación. Pintura técnica según el ambiente: salitre, agentes químicos u operación sumergida.")]),
    parts=dict(h="Simple, robusta e inteligente.", img="ind-anatomia.jpg", alt="Puerta rápida industrial Zelo completa, con ocho componentes numerados", items=[
        ("Motor con freno WEG", "O motorreductor, según el proyecto"), ("Polea motriz", "Transmisión por correa o cadena"), ("Eje superior", "Con soportes y finales de carrera"),
        ("Correa sincronizadora", "Sube y baja la malla sin depender de la gravedad"), ("Columna de acero", "Dimensión estándar 65 × 135 mm"), ("Riel de aluminio", "Guía de la malla"),
        ("Zapata", "Fijación con anclajes"), ("Cierre", "Lona de PVC, malla de poliéster, cables de acero u otros")]),
    opts=dict(k="Cierres y accionamientos", h="Flexible o híbrida, como lo exige la operación.",
              cards=[("ind-abertura.jpg", "Ilustración de las opciones de accionamiento de la puerta rápida", "Opciones flexibles de apertura", "Accionamiento",
                      "Sensor de presencia o de movimiento, lazo inductivo, botonera, cordón de accionamiento, control remoto y otros."),
                     ("ind-sapata.jpg", "Detalle 3D de la columna y de la zapata", "Cierre flexible o híbrido", "Ingeniería",
                      "La malla estándar acepta cualquier material flexible. Si la operación exige un cierre rígido, la ingeniería desarrolla soluciones rígido-flexibles a medida.")],
              lists=[("Materiales de cierre", ["Lona de PVC", "Malla de poliéster", "Cables de acero", "Diversos otros"], None)]),
    apps=["Industria de alimentos y bebidas", "Farmacéutica", "Automotriz", "Muelles de carga y centros logísticos", "Área portuaria", "Minería"],
    spec=[("Operación", [("Velocidad", "hasta 4,0 m/s"), ("Vida de diseño", "más de 1.000.000 de ciclos"), ("Mantenimiento", "cada 30.000 ciclos"), ("Norma", "NR-12 (Brasil)")]),
          ("Motorización", [("Motor", "WEG de 4 polos"), ("Freno", "electromagnético"), ("Alternativa", "motorreductor")]),
          ("Estructura", [("Columna estándar", "65 × 135 mm"), ("Perfil superior", "altura estándar 50 mm"), ("Componentes", "aluminio y acero inoxidable"), ("Dimensiones", "sin límite, según proyecto")]),
          ("Cierre", [("Estándar", "cualquier material flexible"), ("Opciones", "lona de PVC · malla de poliéster · cables de acero"), ("Según proyecto", "rígido-flexible")])],
    band=("Ingeniería a medida", "Diseñamos para el vano que su logística requiera."),
    gallery=[("ind-hero.jpg", "Puertas rápidas Zelo con cierre de malla en un área industrial",
              "dsm-firmenich · Puerto de Pecém, Brasil: 11 puertas, con cierre de malla por los fuertes vientos de la región")],
    faq=[("¿Quién fabrica puertas rápidas industriales en Brasil?",
          "Zelo Equipamentos es fabricante brasileña de puertas rápidas industriales, con fábrica en Betim, Minas Gerais. Las puertas están diseñadas para operación severa 24/7 y alcanzan 4,0 m/s."),
         ("¿Qué puerta rápida usar en el muelle de carga de un centro de distribución?",
          "En los muelles, la puerta tiene que funcionar con polvo, sol, lluvia y viento, todo el día. Las Puertas Rápidas Industriales Zelo fueron diseñadas para eso: la malla se pliega en lugar de enrollarse y se mueve con correas sincronizadas, sin depender de la gravedad."),
         ("¿Cuál es la velocidad de una puerta rápida industrial Zelo?", "Hasta 4,0 m/s, tanto para abrir como para cerrar."),
         ("¿La puerta rápida industrial Zelo cumple con la NR-12?", "Sí. El sistema fue diseñado en total conformidad con la NR-12, la norma brasileña de seguridad en máquinas y equipos."),
         ("¿Quién hace el mantenimiento de la puerta rápida?",
          "El propio equipo de mantenimiento de la planta es capaz de instalar y mantener el equipo. Zelo ofrece capacitación técnica. El intervalo entre mantenimientos es de 30.000 ciclos."),
         ("¿Cuál es el tamaño máximo de una puerta rápida industrial?", "Zelo no trabaja con límite de dimensiones: diseña el equipo para el vano que la logística requiera.")],
)

ES["puerta-rapida-brt"] = dict(
    slug="puerta-rapida-brt", pt="porta-brt", name="Puerta Rápida BRT", tipo="Puerta rápida · transporte público", segs="Transporte",
    title="Puerta Rápida BRT: puerta de andén para estaciones",
    h1="Puerta de andén para estaciones de BRT.",
    lead="Puertas Deslizantes Multiangulares para andenes de transporte público, en operación 24/7.",
    desc="Puertas deslizantes multiangulares para andenes de BRT: impiden caídas a la calzada, controlan la evasión del pasaje y resisten el vandalismo.",
    media={"video": ("brt-bh.mp4", "brt-bh-poster.jpg", "Puertas Zelo en operación en las estaciones del BRT Move, en Belo Horizonte, Brasil"),
           "imgs": [("brt-noite.jpg", "Puertas Zelo en una estación del BRT Move", ""),
                    ("brt-operacao.jpg", "Dibujo de la operación: la puerta se abre para el embarque cuando el autobús se detiene en el andén", "fit")]},
    intro=dict(k="Transporte público", h="Resuelve los problemas operativos de los andenes.",
               ps=["Las Puertas Deslizantes Multiangulares para BRT son equipos de control de acceso diseñados para los andenes intermedios de los sistemas de transporte público.",
                   "Desarrolladas con la experiencia adquirida en los BRT de Recife y Belo Horizonte, impiden caídas a la calzada, controlan la evasión del pasaje, resisten el vandalismo y operan 24/7 con altísima confiabilidad y desempeño."]),
    stats=dict(h="Puerta extremadamente reforzada.", img="brt-hero.jpg", alt="Autobús del BRT Move en una estación con puertas Zelo",
               items=[("5", "mm", "Espesor de las chapas de acero, hasta"), ("24/7", "", "Operación continua"), ("2", "hojas", "Puerta de dos hojas")],
               note="Fabricado en acero, con chapas de hasta 5 mm de espesor, el equipo es ultrarresistente."),
    reasons=dict(h="Diferenciales técnicos y operativos.", items=[
        ("Fabricación en serie, con adaptabilidad", "Producida a escala industrial, se ajusta a diferentes tamaños de andén y mantiene la estandarización visual del sistema."),
        ("Retrofit en infraestructura existente", "Diseñada para instalarse en estaciones ya construidas, sin necesidad de grandes reformas estructurales."),
        ("Formato inclinado, contra el vandalismo", "Diseño angular que cierra por completo el extremo del andén e impide caídas de pasajeros a la calzada, intrusiones, evasiones y permanencia irregular."),
        ("Disponibilidad total (non-stop)", "Funciona con polvo, sol, lluvia, en ambientes húmedos o secos."),
        ("Motorización industrial", "Motores WEG, con par constante, mejor disipación de calor y frenado regular en todos los accionamientos."),
        ("Automatización inteligente", "Sensores ópticos e infrarrojos bidireccionales abren a la llegada y cierran a la salida de los autobuses, con señalización visual (semáforo) y sonora.")]),
    opts=dict(k="Cierres e instalación", h="Se adapta a cualquier arquitectura existente.",
              cards=[("brt-operacao.jpg", "Ilustración de la puerta en operación junto al autobús", "En operación", "Funcionamiento",
                      "La puerta se abre a la llegada del autobús y se cierra a la salida, de forma automática."),
                     ("brt-portas.jpg", "Puertas de dos hojas en montaje en la fábrica", "Puerta de dos hojas", "Construcción",
                      "Perfiles y estructura de acero, cierre de policarbonato compacto transparente de unos 4 mm y sistema antiaplastamiento.")],
              lists=[("Opciones de cierre", ["Chapa perforada", "Policarbonato", "Otros, según proyecto"], "Pintura electrostática de poliéster en negro, blanco o gris.")]),
    apps=["Estaciones de BRT", "Andenes intermedios", "Terminales de transporte", "Industria y proyectos especiales"],
    spec=[("Construcción", [("Estructura", "acero, chapas de hasta 5 mm"), ("Componentes", "aluminio y acero inoxidable"), ("Cierre", "policarbonato compacto ~4 mm"), ("Seguridad", "sistema antiaplastamiento")]),
          ("Acabado", [("Pintura", "electrostática de poliéster"), ("Colores", "negro, blanco o gris"), ("Resistencia", "salitre · químicos · intemperie")]),
          ("Automatización", [("Motores", "WEG"), ("Sensores", "ópticos e infrarrojos bidireccionales"), ("Señalización", "visual (semáforo) y sonora")]),
          ("Dimensiones", [("Vano", "sin límite, según proyecto"), ("Estandarización", "se mantiene en estaciones diferentes")])],
    band=("Ingeniería a medida", "Diseñamos para el vano que su andén requiera."),
    gallery=[("brt-hero.jpg", "BRT Move en Belo Horizonte", "BRT de Belo Horizonte con las puertas Zelo"),
             ("brt-noite.jpg", "Puertas Zelo en la estación", "Las puertas en la estación")],
    faq=[("¿Quién fabrica puertas de andén para estaciones de BRT en Brasil?",
          "Zelo Equipamentos fabrica la Puerta Rápida BRT: puertas deslizantes multiangulares para andenes de transporte público, desarrolladas con la experiencia adquirida en los BRT de Recife y Belo Horizonte."),
         ("¿Para qué sirve la puerta de andén en una estación de BRT?",
          "Para cerrar el andén cuando no hay un autobús detenido. Impide caídas de pasajeros a la calzada, controla la evasión del pasaje y resiste el vandalismo."),
         ("¿Se puede instalar la Puerta Rápida BRT en estaciones ya construidas?", "Sí. Fue diseñada para instalarse en estaciones ya construidas, sin necesidad de grandes reformas estructurales."),
         ("¿Cómo sabe la puerta que llegó el autobús?",
          "Sensores ópticos e infrarrojos bidireccionales abren la puerta a la llegada y la cierran a la salida de los autobuses, con señalización visual (semáforo) y sonora.")],
)

ES["zelo-mobi"] = dict(
    slug="zelo-mobi", pt="zelo-mobi", name="Zelo Mobi", tipo="Puerta vertical para peatones", segs="Alta seguridad · Transporte · Industria",
    title="Zelo Mobi: puerta vertical y esclusa para peatones",
    h1="Puerta peatonal que deja pasar a una persona por vez.",
    lead="Apertura vertical y validación controlada, como puerta única o con dos puertas en secuencia (esclusa doble).",
    desc="Puerta vertical para peatones con validación individual. Puerta única o esclusa doble, con aproximadamente 1 segundo por puerta.",
    media={"video": ("mobi-clausura.mp4", "mobi-clausura-poster.jpg", "Paso por el Zelo Mobi, con dos puertas en secuencia, en una estación de BRT"),
           "imgs": [("mobi-hero.jpg", "Zelo Mobi instalado en una estación del BRT de Recife, Brasil", "")]},
    flow=["Se abre la 1.ª puerta", "La persona entra", "Se cierra la 1.ª puerta", "El sistema valida", "Se abre la 2.ª puerta"],
    intro=dict(k="Verificación individual rigurosa", h="Las puertas suben y bajan. No se ocupa ningún espacio lateral.",
               ps=["El Zelo Mobi es un equipo de control de acceso desarrollado para ambientes que exigen una verificación individual rigurosa. A diferencia de los sistemas convencionales, que dependen de la apertura lateral, fue diseñado bajo el concepto de apertura vertical y validación controlada.",
                   "En esclusa doble, la primera puerta se abre, la persona entra en el espacio intermedio, el sistema valida (por cámara, biometría, documento o intercomunicador), verifica que no haya entrado nadie más y solo entonces la segunda puerta libera el acceso."]),
    stats=dict(h="El flujo se mantiene, sin filas.", img="mobi-hero.jpg", alt="Zelo Mobi instalado en una estación del BRT de Recife, Brasil",
               items=[("~1", "s", "Apertura y cierre por puerta"), ("2", "puertas", "En secuencia en el sistema de esclusa"), ("0", "cm", "De espacio lateral para abrir")],
               note="Arquitectura Smart Lock: en el sistema doble, el bloqueo inteligente impide la apertura simultánea de las dos puertas."),
    reasons=dict(h="Diferenciales técnicos y operativos.", items=[
        ("Apertura vertical", "No requiere espacios laterales. Ideal para instalaciones con restricciones de dimensión."),
        ("Puerta única o sistema doble", "Una puerta con validación de acceso, o dos puertas en secuencia que crean una antecámara de validación."),
        ("Velocidad de operación", "Apertura y cierre ultrarrápidos, en aproximadamente 1 segundo por puerta."),
        ("Arquitectura Smart Lock", "La segunda puerta solo se libera después del cierre completo de la primera y de la validación del ocupante de la antecámara."),
        ("Estructura robusta", "Perfiles de acero, con cierre de malla de acero, chapas perforadas, policarbonato u otros. Componentes de acero, acero inoxidable y aluminio."),
        ("Integración con cualquier validación", "Cámaras, biometría, lectores de documentos, reconocimiento facial, intercomunicadores, tarjetas de acceso o sensores de presencia, con validación local o remota.")]),
    opts=dict(k="Cierres", h="Malla 100% de acero o el cierre que pida el proyecto.",
              cards=[("mobi-tela.jpg", "Detalle de la malla de acero del Zelo Mobi", "Malla 100% de acero", "Cierre", "Malla de acero para máxima resistencia en accesos peatonales.")],
              lists=[("Opciones de cierre", ["Malla de acero", "Chapas perforadas", "Policarbonato", "Otros, según proyecto"], "Pintura técnica a medida, según la necesidad del ambiente.")]),
    apps=["Joyerías y relojerías", "Control en sistemas BRT", "Bancos y sucursales", "Porterías de alta seguridad", "Grandes obras", "Centros penitenciarios", "Tiendas de productos de alto valor"],
    spec=[("Operación", [("Apertura", "vertical"), ("Tiempo por puerta", "aprox. 1 s"), ("Configuración", "puerta única o esclusa doble")]),
          ("Estructura", [("Perfiles", "acero"), ("Componentes", "acero, acero inoxidable y aluminio"), ("Pintura", "técnica, según el ambiente")]),
          ("Validación", [("Integraciones", "cámara · biometría · facial · documento"), ("También", "intercomunicador · tarjeta · sensor de presencia"), ("Modo", "local o remoto")])],
    gallery=[("mobi-hero.jpg", "Zelo Mobi en una estación de BRT", "BRT de Recife con las puertas Zelo")],
    faq=[("¿Cómo controlar el acceso de peatones con una esclusa?",
          "Con dos puertas en secuencia. La primera puerta se abre, la persona entra en el espacio intermedio, el sistema valida (por cámara, biometría, documento o intercomunicador), verifica que no haya entrado nadie más y solo entonces la segunda puerta libera el acceso. El Zelo Mobi lo hace con puertas de apertura vertical."),
         ("¿Qué es el Zelo Mobi?",
          "Es una puerta vertical para peatones con validación individual, fabricada por Zelo Equipamentos. Funciona como puerta única o en esclusa doble, con aproximadamente 1 segundo por puerta."),
         ("¿El Zelo Mobi funciona con reconocimiento facial?",
          "Sí. Se integra con cámaras, biometría, lectores de documentos, reconocimiento facial, intercomunicadores, tarjetas de acceso o sensores de presencia, con validación local o remota."),
         ("¿Cuánto espacio lateral ocupa el Zelo Mobi?", "Ninguno. Las puertas suben y bajan, sin ocupar espacio lateral.")],
)
ORDER = ["smart-gate", "puertas-rapidas-industriales", "puerta-rapida-brt", "zelo-mobi"]
PAGE = {s: f"es/productos/{s}.html" for s in ORDER}
# produtos que ainda só existem em português: aparecem no catálogo em espanhol com o aviso do idioma
SOLO_PT = [("smart-fold", "Zelo Smart Fold", "Portón rápido de dos hojas, con apertura central sincronizada. Para garajes con poco espacio lateral o techo bajo."),
           ("zelo-marketing", "Zelo Marketing", "Reemplaza las barreras de estacionamiento y convierte el acceso de vehículos en espacio publicitario."),
           ("zelo-ultra", "Zelo Ultra", "Puerta rápida de apertura vertical con malla 100% de acero, para garajes de edificios, centros comerciales y vanos de peatones o vehículos.")]
CASOS = [("BRT Move", "Transporte · Belo Horizonte, Brasil", "brt-hero.jpg", "Puertas antiintrusión de acero instaladas en los andenes de las estaciones del sistema BRT.", "puerta-rapida-brt"),
         ("dsm-firmenich", "Industria · Puerto de Pecém, Brasil", "ind-hero.jpg", "11 puertas rápidas en una fábrica de alimento para animales. Los fuertes vientos de la región exigieron un cierre de malla.", "puertas-rapidas-industriales"),
         ("Hospital Israelita Albert Einstein", "Comercio", "caso-einstein.jpg", "Zelo Smart Gate en el acceso de vehículos del estacionamiento.", "smart-gate")]


# ---------- blocos comuns ----------
def build_all(B):
    e, sec, hero, cimg = B.e, B.sec, B.hero, B.cimg
    LIVE, OUT, VER, P, c = B.LIVE, B.OUT, B.VER, B.P, B.CONTACT

    def head(R, path, title, desc):
        return f"""<!doctype html>
<html lang="es" data-root="{R}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="{R}assets/img/favicon.png">
{hreflang(LIVE, ALT_PT[path])}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}assets/site.css?v={VER}">
</head>
<body>
<a class="sr" href="#conteudo">Saltar al contenido</a>
"""

    def header(R, path, active):
        E = R + "es/"
        nav = "".join(f'<a href="{E}{u}"{" class=\"on\" aria-current=\"page\"" if a == active else ""}>{t}</a>'
                      for u, t, a in (("index.html", "Inicio", "inicio"), ("productos.html", "Productos", "productos"), ("contacto.html", "Contacto", "contacto")))
        return f"""<header class="site es"><div class="wrap">
<a class="logo" href="{E}index.html" aria-label="Zelo Equipamentos, página de inicio"><img src="{R}assets/img/logo-zelo.png" alt="Zelo Equipamentos"></a>
<button class="burger" type="button" aria-label="Abrir el menú" aria-expanded="false"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<nav class="nav" aria-label="Principal">{nav}
<a class="lang" href="{R}{ALT_PT[path]}" lang="pt-BR" hreflang="pt-BR">Português</a></nav>
<a class="btn sm" href="{E}contacto.html">Solicitar cotización</a>
</div></header>
<main id="conteudo">
"""

    def footer(R, path):
        E = R + "es/"
        prods = "".join(f'<a href="{R}{PAGE[s]}">{e(ES[s]["name"])}</a>' for s in ORDER)
        return f"""</main>
<footer class="foot"><div class="wrap cols">
<div><img src="{R}assets/img/logo-zelo.png" alt="Zelo Equipamentos"><span>Portones y puertas rápidas, automáticas e inteligentes. Soluciones para industrias, condominios y comercios. Fabricante brasileña, en Betim, Minas Gerais.</span></div>
<div><h4>PRODUCTOS</h4>{prods}<a href="{E}productos.html">Todos los productos</a></div>
<div><h4>EMPRESA</h4><a href="{E}index.html#empresa">Sobre Zelo</a><a href="{E}contacto.html">Contacto y cotización</a>
<a href="{R}projetos.html" lang="pt-BR" hreflang="pt-BR">Proyectos (en portugués)</a><a href="{R}blog.html" lang="pt-BR" hreflang="pt-BR">Blog (en portugués)</a><a href="{R}politica-de-privacidade/" lang="pt-BR" hreflang="pt-BR">Política de privacidad (en portugués)</a></div>
<div><h4>IDIOMA</h4><a href="{R}{ALT_PT[path]}" lang="pt-BR" hreflang="pt-BR">Português</a><span class="w">Español</span></div>
<div><h4>CONTACTO</h4><span class="w">{TEL}</span><span class="w">{WA} · WhatsApp</span><span class="w">{c["email"]}</span><span class="w">{c["ig"]}</span>
<h4 style="margin-top:20px">DIRECCIÓN</h4><span class="w">{c["rua"]}</span><span class="w">{c["bairro"]}</span><span class="w">Betim, Minas Gerais, Brasil · CEP 32689-314</span></div>
</div>
<div class="wrap redes"><h4>REDES SOCIALES</h4><div><a href="https://www.instagram.com/zeloprotege/" target="_blank" rel="noopener me">Instagram</a><a href="https://www.facebook.com/zeloprotege/" target="_blank" rel="noopener me">Facebook</a><a href="https://www.linkedin.com/company/zelo-protege/" target="_blank" rel="noopener me">LinkedIn</a><a href="https://www.youtube.com/@zeloprotege" target="_blank" rel="noopener me">YouTube</a><a href="https://x.com/ZeloProtege" target="_blank" rel="noopener me">X</a><a href="https://www.threads.com/@zeloprotege" target="_blank" rel="noopener me">Threads</a><a href="https://br.pinterest.com/zeloequipamentos/" target="_blank" rel="noopener me">Pinterest</a></div></div>
<div class="wrap end"><span>{c["razao"]}</span><span>www.zeloprotege.com</span></div></footer>
<a class="wa" href="{B.WA_LINK}" target="_blank" rel="noopener">WhatsApp</a>
<script src="{R}assets/site.js?v={VER}"></script>
</body></html>
"""

    def write(path, title, desc, body, active=None):
        R = "../" * path.count("/")
        full = os.path.join(OUT, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        out = head(R, path, title, desc) + header(R, path, active) + body + footer(R, path)
        out = out.replace('aria-label="Você está em"', 'aria-label="Usted está en"')
        with open(full, "w", encoding="utf-8") as f:
            f.write(out)

    def card(R, s):
        p = ES[s]
        return (f'<a class="card" href="{R}{PAGE[s]}">{cimg(R, P[p["pt"]]["card"], p["name"])}'
                f'<div class="in"><span class="tag">{e(p["tipo"])}</span><h3>{e(p["name"])}</h3><p>{e(p["desc"])}</p><span class="more">Ver el producto →</span></div></a>')

    def vbtn(R, f, po, cap):
        return (f'<button class="vbtn" type="button" data-video="{R}assets/video/{f}" aria-label="{e("Ver el video: " + cap)}">'
                f'<img src="{R}assets/img/{po}" alt=""><span class="play" aria-hidden="true"></span></button>')

    def media(R, m):
        if m.get("video2"):
            return '<div class="media two">' + vbtn(R, *m["video"]) + vbtn(R, *m["video2"]) + "</div>"
        return ('<div class="media' + (" one" if len(m["imgs"]) == 1 else "") + '">' + vbtn(R, *m["video"]) +
                "".join(f'<img src="{R}assets/img/{im}" alt="{e(al)}"{" class=\"fit\"" if cls else ""}>' for im, al, cls in m["imgs"]) + "</div>")

    def texto(ps):
        out = f"<p>{e(ps[0])}</p>"
        if len(ps) > 1:
            out += '<details class="mais"><summary>Leer más</summary>' + "".join(f"<p>{e(x)}</p>" for x in ps[1:]) + "</details>"
        return out

    def cotizacion(R, produto=None, title="Solicite la cotización de su portón o puerta.", id_="cotizacion"):
        popts = '<option value="">No lo sé, quiero una recomendación</option>' + "".join(
            f'<option{" selected" if s == produto else ""}>{e(ES[s]["name"])}</option>' for s in ORDER) + "<option>Otro producto Zelo</option>"
        return sec(f"""<div class="g2 top">
<div><div class="kicker">Cotización</div><h2 class="h">{e(title)}</h2><div class="rule" style="margin:22px 0"></div>
<p class="sub">Cuéntenos cómo es su entrada y reciba la solución indicada por un consultor de Zelo.</p>
<p class="sub">Fabricamos en Betim, Minas Gerais, Brasil. Si su proyecto está fuera de Brasil, indique la ciudad y el país.</p>
<p class="alt" style="margin-top:22px">¿Prefiere hablar directamente? {TEL} · <a href="{B.WA_LINK}" target="_blank" rel="noopener">WhatsApp {WA}</a> · <a href="mailto:{c['email']}">{c['email']}</a></p></div>
<form class="form" data-wa="Solicitud de cotización desde el sitio de Zelo (español)">
<div class="f"><label for="o-seg">Segmento</label><select id="o-seg"><option>Condominios y residencias</option><option>Industria y logística</option><option>Comercio y estacionamientos</option><option>Transporte e infraestructura</option><option>Alta seguridad</option></select></div>
<div class="f"><label for="o-produto">Producto de interés</label><select id="o-produto">{popts}</select></div>
<div class="f"><label for="o-acesso">Quién pasa por la entrada</label><select id="o-acesso"><option>Vehículos</option><option>Peatones</option><option>Vehículos y peatones</option></select></div>
<div class="f"><label for="o-vao">Vano aproximado (ancho × alto)</label><input id="o-vao" type="text" placeholder="ej.: 4 × 2,5 m"></div>
<div class="f"><label for="o-cidade">Ciudad y país</label><input id="o-cidade" type="text" autocomplete="address-level2"></div>
<div class="f"><label for="o-nome">Nombre</label><input id="o-nome" type="text" autocomplete="name" required></div>
<div class="f full"><label for="o-zap">WhatsApp o teléfono, con código de país</label><input id="o-zap" type="tel" autocomplete="tel" required></div>
<button class="btn full" type="submit">Enviar la solicitud por WhatsApp</button>
</form></div>""", "dark", id_)

    def dots(n):
        return f'<span role="img" aria-label="{n} de 3">' + "●" * n + "○" * (3 - n) + "</span>"

    # ---------- página de produto ----------
    def product_page(s):
        p, pt = ES[s], P[ES[s]["pt"]]
        path = PAGE[s]
        R = "../../"
        acts = '<a class="btn" href="#cotizacion">Solicitar cotización</a><a class="btn ghost" href="#datos">Ver la ficha técnica</a>'
        b = hero(R, pt["hero"], f'{p["tipo"]} · {p["segs"]}', p["h1"], p["lead"], name=p["name"], acts=acts, show=True,
                 crumb=[("Productos", "es/productos.html"), (p["name"], None)])
        i = p["intro"]
        b += sec(f'<div class="g2"><div class="body"><div class="kicker">{e(i["k"])}</div><h2 class="h">{e(i["h"])}</h2>' + texto(i["ps"]) + "</div>" + media(R, p["media"]) + "</div>" +
                 ('<div class="kicker" style="margin-top:56px">Cómo funciona, paso a paso</div><ol class="flow">' + "".join(f"<li><span>{e(x)}</span></li>" for x in p["flow"]) + "</ol>" if p.get("flow") else ""), "", "presentacion")
        st = p["stats"]
        b += sec(f'<div class="kicker">Visión general</div><h2 class="h">{e(st["h"])}</h2>' +
                 f'<img class="photo mt" src="{R}assets/img/{st["img"]}" alt="{e(st["alt"])}" loading="lazy">' +
                 '<div class="stats mt">' + "".join(f'<div class="stat"><b>{e(a)}{f" <span>{e(u)}</span>" if u else ""}</b><i>{e(l)}</i></div>' for a, u, l in st["items"]) +
                 f'</div><p class="note">{e(st["note"])}</p>', "dark", "vision-general")
        r = p["reasons"]
        b += sec(f'<div class="kicker">Puntos destacados</div><h2 class="h">{e(r["h"])}</h2><div class="reasons mt">' +
                 "".join(f'<div class="reason"><div class="n">{k + 1:02d}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for k, (t, d) in enumerate(r["items"])) + "</div>", "", "destacados")
        if p.get("parts"):
            d = p["parts"]
            b += sec(f'<div class="kicker">Diseño</div><h2 class="h">{e(d["h"])}</h2><div class="g2 top mt">'
                     f'<div class="frame"><img src="{R}assets/img/{d["img"]}" alt="{e(d["alt"])}" loading="lazy"></div><ol class="parts">' +
                     "".join(f'<li><span class="n">{k + 1}</span><span><strong>{e(t)}</strong><span>{e(x)}</span></span></li>' for k, (t, x) in enumerate(d["items"])) + "</ol></div>", "soft", "diseno")
        o = p["opts"]
        inner = f'<div class="kicker">{e(o["k"])}</div><h2 class="h">{e(o["h"])}</h2>'
        inner += '<div class="g3 mt">' + "".join(
            f'<article class="card"><img src="{R}assets/img/{im}" alt="{e(al)}" loading="lazy"><div class="in"><span class="tag">{e(tag)}</span><h3>{e(t)}</h3><p>{e(d)}</p></div></article>'
            for im, al, t, tag, d in o["cards"]) + "</div>"
        cols = ""
        for t, items, note in o.get("lists", []):
            cols += f'<div><h3 class="listh">{e(t)}</h3><ul class="tags">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>" + (f'<p class="small">{e(note)}</p>' if note else "") + "</div>"
        if o.get("colors"):
            t, names, note = o["colors"]
            hexes = [h for _, h in pt["opts"]["colors"][1]]
            assert len(names) == len(hexes)
            cols += f'<div><h3 class="listh">{e(t)}</h3><ul class="sw">' + "".join(f'<li><span style="background:{h}"></span>{e(n)}</li>' for n, h in zip(names, hexes)) + f'</ul><p class="small">{e(note)}</p></div>'
        if cols:
            inner += f'<div class="g2 top mt">{cols}</div>'
        b += sec(inner, "" if p.get("parts") else "soft", "opciones")
        b += sec('<div class="kicker">Aplicaciones</div><h2 class="h">Dónde se usa.</h2><ul class="tiles mt">' + "".join(f"<li>{e(x)}</li>" for x in p["apps"]) + "</ul>" +
                 f'<p class="small" style="margin-top:22px">Vea los <a href="{R}projetos.html" lang="pt-BR" hreflang="pt-BR" style="color:#8FAEF2">proyectos realizados (en portugués)</a> o <a href="#cotizacion" style="color:#8FAEF2">hable con Zelo</a>.</p>', "dark", "aplicaciones")
        if p.get("cmp"):
            cm, ptr = p["cmp"], pt["cmp"]["rows"]
            assert len(cm["rows"]) == len(ptr)
            rows = "".join(f'<tr><th scope="row">{e(l)}</th><td class="us">{dots(a)}</td><td>{dots(x)}</td><td>{dots(y)}</td></tr>' for l, (_, a, x, y) in zip(cm["rows"], ptr))
            b += sec(f'<div class="kicker">Desempeño comparado</div><h2 class="h">{e(cm["h"])}</h2><div class="scroll mt"><table class="cmp"><thead><tr><th scope="col">CRITERIO</th>'
                     f'<th scope="col" class="us">{e(cm["cols"][0]).upper()}</th><th scope="col">{e(cm["cols"][1]).upper()}</th><th scope="col">{e(cm["cols"][2]).upper()}</th></tr></thead><tbody>{rows}</tbody></table></div>'
                     f'<p class="small">{e(cm["note"])}</p>', "soft", "comparativo")
        groups = "".join(f'<div><h3>{e(g)}</h3><dl>' + "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in rows) + "</dl></div>" for g, rows in p["spec"])
        if p.get("downloads"):
            assert len(p["downloads"]) == len(pt["downloads"])
            groups += '<div><h3>Descargas (en portugués)</h3><ul class="dl">' + "".join(
                f'<li><a href="{u}" lang="pt-BR" hreflang="pt-BR">{e(t)} <span aria-hidden="true">PDF ↓</span></a></li>' for t, (_, u) in zip(p["downloads"], pt["downloads"])) + "</ul></div>"
        band = f'<div class="band"><div class="kicker">{e(p["band"][0])}</div><div>{e(p["band"][1])}</div></div>' if p.get("band") else ""
        b += sec(f'<div class="kicker">Datos técnicos</div><h2 class="h">Especificaciones del equipo.</h2><div class="spec mt">{groups}</div>{band}', "", "datos")
        if p.get("gallery"):
            b += sec('<div class="kicker">Galería</div><h2 class="h">En operación.</h2><div class="gal mt">' + "".join(
                f'<figure><img src="{R}assets/img/{im}" alt="{e(al)}" loading="lazy"><figcaption>{e(cap)}</figcaption></figure>' for im, al, cap in p["gallery"]) + "</div>", "dark", "galeria")
        b += sec('<div class="kicker">Cómo funciona</div><h2 class="h">Preguntas frecuentes</h2><div class="faq mt">' +
                 "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"]) + "</div>", "", "faq")
        b += sec('<div class="kicker">Vea también</div><h2 class="h">Otros portones y puertas Zelo.</h2><div class="g3 mt">' + "".join(card(R, x) for x in ORDER if x != s) + "</div>", "soft")
        b += cotizacion(R, s)
        ld = {"@context": "https://schema.org", "@type": "Product", "name": p["name"], "description": p["desc"], "category": p["tipo"], "inLanguage": "es",
              "image": LIVE + "assets/img/" + pt["card"], "url": url(LIVE, path),
              "brand": {"@type": "Brand", "name": "Zelo"}, "manufacturer": {"@type": "Organization", "name": "Zelo Equipamentos", "url": LIVE}}
        b += f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
        fq = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "es",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
        b += f'<script type="application/ld+json">{json.dumps(fq, ensure_ascii=False)}</script>\n<!--og:{LIVE}assets/img/{pt["card"]}-->\n'
        write(path, p["title"] + " · Zelo Equipamentos", p["desc"], b, "productos")

    # ---------- início ----------
    R = "../"
    chips = '<div class="chips">' + "".join(f'<a href="{R}{PAGE[s]}">{e(ES[s]["name"])}</a>' for s in ORDER) + "</div>"
    b = hero(R, None, "Zelo Equipamentos · Fabricante", "Portones y puertas rápidas para garajes, industrias y comercios.",
             "El Zelo Smart Gate abre y cierra en aproximadamente 1 segundo. Fabricamos en Betim, Minas Gerais, Brasil.", extra=chips, small=True)
    assert b.count('<section class="hero sm" style="">') == 1
    b = b.replace('<section class="hero sm" style="">', '<section class="hero sm grad">')
    b += sec('<div class="kicker">Tecnología Zelo</div><h2 class="h">El Zelo Smart Gate abre y cierra en aproximadamente 1 segundo.</h2>'
             '<div class="stats mt"><div class="stat"><b>~1 <span>s</span></b><i>Ciclo del Zelo Smart Gate, el portón de garaje</i></div><div class="stat"><b>4 <span>m/s</span></b><i>Velocidad de las puertas industriales, hasta</i></div>'
             '<div class="stat"><b>400<span>+</span></b><i>Centros de servicio y distribuidores en Brasil</i></div><div class="stat"><b>5 M<span>+</span></b><i>Usuarios</i></div></div>'
             '<p class="note">Funcionan con polvo, sol, lluvia y viento. Son simples de instalar y de mantener, con cierre en diversos materiales. Tecnología propia y patentada.</p>', "dark")
    b += sec('<div class="kicker">Productos</div><h2 class="h">Portones y puertas Zelo.</h2><div class="g4 mt">' + "".join(card(R, s) for s in ORDER) +
             f'</div><div class="acts" style="margin-top:36px"><a class="btn line" href="{R}es/productos.html">Ver todos los productos</a></div>', "soft")
    b += sec('<div class="kicker">Donde Zelo abre puertas</div><h2 class="h">Algunos equipos en operación.</h2><p class="sub">De condominios e industrias a sistemas de transporte público.</p><div class="g3 mt">' + "".join(
        f'<article class="card">{cimg(R, im, t)}<div class="in"><span class="tag">{e(tag)}</span><h3>{e(t)}</h3><p>{e(d)}</p><a class="more" href="{R}{PAGE[s]}">{e(ES[s]["name"])} →</a></div></article>'
        for t, tag, im, d, s in CASOS) + "</div>", "dark")
    b += sec('<div class="kicker">Donde Zelo abre puertas</div><h2 class="h">Clientes</h2><ul class="logos mt">' + "".join(
        f'<li class="{bg}"><img src="{R}assets/img/clientes/{f}.jpg" alt="{e(n)}" loading="lazy"></li>' for f, n, bg in B.CLIENT_LOGOS) + "</ul>", "", "clientes")
    b += sec(f"""<div class="g2"><div class="body"><div class="kicker">Sobre Zelo</div><h2 class="h">Fabricante brasileña de portones y puertas rápidas.</h2>
<p>Zelo ofrece soluciones eficientes e innovadoras en control de acceso. Fundada en 2008 en Belo Horizonte como una empresa de proyectos, se convirtió en fabricante de equipos exclusivos.</p>
<p>Hoy está instalada en el Distrito Industrial de Betim, en Minas Gerais, con alta capacidad de montaje y un equipo propio de ingeniería y de investigación y desarrollo de nuevos productos.</p>
<p>En Brasil, la red de Zelo tiene más de 400 centros de servicio y distribuidores, con presencia en todos los estados, y más de 5 millones de usuarios.</p></div>
<img class="photo tall" src="{R}assets/img/equipe-fabrica.jpg" alt="Equipo de Zelo en la fábrica de Betim, Brasil" loading="lazy"></div>""", "soft", "empresa")
    b += cotizacion(R)
    write("es/index.html", "Zelo Equipamentos · Portones y puertas rápidas para garajes, industrias y comercios",
          "Fabricante brasileña de portones y puertas rápidas para garajes, industrias y comercios. El Zelo Smart Gate abre y cierra en aproximadamente 1 segundo.", b, "inicio")

    # ---------- catálogo ----------
    b = hero(R, "render-porta.jpg", "Productos", "Portones y puertas rápidas Zelo.", "Equipos exclusivos y patentados, desarrollados por la ingeniería de Zelo.", small=True, strip=False)
    b += sec('<div class="kicker">Catálogo 2026</div><h2 class="h">Productos con página en español.</h2><div class="g4 mt">' + "".join(card(R, s) for s in ORDER) + "</div>")
    b += sec('<div class="kicker">Más productos</div><h2 class="h">Otros equipos de la línea Zelo.</h2><p class="sub">Las páginas de estos productos están en portugués.</p><div class="g3 mt">' + "".join(
        f'<a class="card" href="{R}produtos/{s}.html" lang="pt-BR" hreflang="pt-BR">{cimg(R, P[s]["card"], n)}<div class="in"><span class="tag">Página en portugués</span><h3>{e(n)}</h3><p lang="es">{e(d)}</p><span class="more">Ver el producto →</span></div></a>'
        for s, n, d in SOLO_PT) + f'</div><div class="acts" style="margin-top:36px"><a class="btn line" href="{R}produtos.html" lang="pt-BR" hreflang="pt-BR">Catálogo completo (en portugués)</a></div>', "soft")
    b += cotizacion(R)
    write("es/productos.html", "Productos · Zelo Equipamentos",
          "Catálogo de portones y puertas rápidas Zelo: Zelo Smart Gate, Puertas Rápidas Industriales, Puerta Rápida BRT y Zelo Mobi.", b, "productos")

    for s in ORDER:
        product_page(s)

    # ---------- contato ----------
    b = hero(R, "zsg-portaria.jpg", "Contacto", "Hable con Zelo.", "Solicite una cotización o consulte sus dudas con un consultor.", small=True, strip=False)
    b += cotizacion(R, title="Solicite su cotización.")
    b += sec(f"""<div class="g2 top"><div><div class="kicker">Contáctenos</div><h2 class="h">Otros asuntos.</h2>
<ul class="plain mt"><li><strong>Teléfono</strong> · {TEL}</li><li><strong>WhatsApp</strong> · {WA}</li><li><strong>Comercial</strong> · {COM}</li>
<li><strong>Correo electrónico</strong> · <a href="mailto:{c['email']}">{c['email']}</a> · <a href="mailto:{c['email2']}">{c['email2']}</a></li>
<li><strong>Dirección</strong> · {c['rua']}, {c['bairro']}, Betim, Minas Gerais, Brasil · CEP 32689-314</li><li><strong>Instagram</strong> · <a href="https://www.instagram.com/zeloprotege/">{c['ig']}</a></li>
<li><strong>Otras redes</strong> · <a href="https://www.youtube.com/channel/UCgPidBJI4Xi-bcm_x4mQUHA">YouTube</a>, <a href="https://www.facebook.com/zeloprotege/">Facebook</a>, <a href="https://x.com/ZeloProtege">X</a>, <a href="https://www.threads.com/@zeloprotege">Threads</a>, <a href="https://www.linkedin.com/company/zelo-protege/">LinkedIn</a> y <a href="https://br.pinterest.com/zeloequipamentos/">Pinterest</a></li></ul></div>
<form class="form" data-wa="Mensaje desde el sitio de Zelo (español)">
<div class="f"><label for="c-nome">Nombre</label><input id="c-nome" type="text" required></div>
<div class="f"><label for="c-email">Correo electrónico</label><input id="c-email" type="email"></div>
<div class="f"><label for="c-zap">WhatsApp o teléfono, con código de país</label><input id="c-zap" type="tel" required></div>
<div class="f"><label for="c-cidade">Ciudad y país</label><input id="c-cidade" type="text"></div>
<div class="f full"><label for="c-msg">Mensaje</label><textarea id="c-msg"></textarea></div>
<button class="btn full" type="submit">Enviar por WhatsApp</button></form></div>""", "soft", "contactenos")
    b += sec(f"""<div class="kicker">Dónde estamos</div><h2 class="h">Fábrica en Betim, Minas Gerais, Brasil.</h2>
<p class="sub">{c['rua']}, {c['bairro']}, Betim, Minas Gerais, Brasil. Atención de lunes a jueves, de 7 a 17 h, y los viernes, de 7 a 16 h (hora de Brasilia).</p>
<div class="mt" style="border-radius:14px;overflow:hidden;border:1px solid rgba(0,0,0,.08);line-height:0"><iframe title="Mapa: Zelo Equipamentos en Betim, Minas Gerais, Brasil" src="https://www.google.com/maps?q=Zelo+Protege,+Rua+Toyota,+789,+Betim,+MG&amp;output=embed&amp;hl=es" width="100%" height="420" style="border:0;display:block" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
<p class="mt"><a class="btn line" href="https://www.google.com/maps?cid=16170224361792444167" target="_blank" rel="noopener">Abrir en Google Maps</a></p>""", "", "donde-estamos")
    write("es/contacto.html", "Contacto y cotización · Zelo Equipamentos", "Solicite una cotización o hable con un consultor de Zelo por WhatsApp, teléfono o correo electrónico.", b, "contacto")
    return len(ORDER) + 3
