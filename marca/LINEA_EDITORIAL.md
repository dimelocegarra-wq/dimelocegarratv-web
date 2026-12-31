# Dímelo Cegarra TV — Línea editorial y archivos de marca

**Léelo entero antes de editar o publicar cualquier cosa de Juan Cegarra.**
Repositorio: `dimelocegarra-wq/dimelocegarratv-web` → carpeta `marca/`.
Clonar: `git clone https://github.com/dimelocegarra-wq/dimelocegarratv-web.git`

## Quién es y cómo trabajar con él
- Juan Cegarra, exjugador (Trujillanos FC, Inter de Valencia, Atlético Trujillo), coach certificado US Soccer, de Valera, Trujillo (Venezuela), vive en Winter Haven, Florida.
- Escribe en español, sabe poco de tecnología: instrucciones paso a paso.
- **Primero debatimos, luego accionamos.** Nada se publica ni se envía sin su "ok".
- Quiere opinión honesta, no que le digan a todo que sí.
- Sello: "Para los que sentimos la pasión por el fútbol".
- Eslogan: "Cuando la pasión se convierte en análisis".

## Los dos pilares del canal
1. **Análisis con ojo de coach:** Real Madrid, Vinotinto y Trujillanos FC.
2. **Fútbol formativo:** padres, niños, clínicas y eventos (Royal Eleven, YWC, Orlando Soccer Cup).
- Noticias sueltas (CR7, etc.) son contenido de apoyo. Cuenta regresiva de CR7 hacia el gol 1000.

## Archivos de esta carpeta
| Carpeta | Qué hay | Uso |
|---|---|---|
| `cierre/Cierre_Oficial_Vertical_9x16.mp4` | Cierre oficial con su música ORIGINAL (8.3 s) | Al final de TODO reel o short |
| `cierre/Despedida_Original_Horizontal_16x9.mp4` | La despedida original horizontal | Videos de YouTube/Facebook horizontales |
| `musica/Cancion_Dimelo_Cegarra_TV.mp3` | La canción del canal (la de sus hijos) | Única música de identidad |
| `logos/Logo_Dimelo_Cegarra_TV.png` | Logo limpio, transparente | Siempre limpio: sin gorrito ni adornos |
| `intros/Intro_YouTube_Aprobado_16x9.mp4` | **Intro OFICIAL aprobado, SIN la marca "AI" de la esquina (30 s)** | Inicio de videos de YouTube y Facebook horizontales |
| `intros/Intro_Programa_Carlitos_16x9.mp4` | Intro original largo de Carlitos (55 s) | Solo si Juan lo pide |
| `intros/Intro_Serie_De_Quien_Es_El_Sueno_9x16.mp4` | Intro de la serie formativa | Capítulos de "¿De quién es el sueño?" |
| `fuentes/` | Anton y Poppins | Ver tipografía |
| `plantillas/` | Fondo de estudio animado, barra de nombre, banda de publicidad, plantilla Trujillanos | Gráficos |
| `patrocinantes/` | Logos de los patrocinantes | Pausa comercial |
| `scripts/imagen_a_video.py` | Flyer → reel 9:16 con cierre | `python3 marca/scripts/imagen_a_video.py flyer.jpg salida.mp4 18` |

⚠️ Hubo una versión vieja del cierre con **música equivocada** (`Cierre_Dimelo_Cegarra_TV.mp4`, `cierre_s.mp4`). No la uses: el bueno es el de esta carpeta.

## Reglas de edición
- **Volumen de la canción:** a 0.7 cuando no hay voz (flyers). Bajo la voz de Juan va al mínimo, a 0.012: "solamente para identificar que soy yo". La voz va normalizada a -14 LUFS.
- **Cortes:** invisibles, de corrido. Nada de frase por frase. Se corta justo al terminar la despedida.
- **Velocidad:** 1.0. Solo si el video pasa de 3 minutos, 1.10.
- **Subtítulos:** Poppins fina, con la palabra clave en cursiva dorada (`\i1\c&H0028C8FF&` en ASS). Anton para ganchos, números y títulos. Efectos variados durante todo el video, no planos.
- **Gráfica de TV:** estilo ESPN, beIN Sports o TNT. Nada de lámina de PowerPoint. Textos grandes con sombra y borde, y fondos en movimiento (nunca azul quieto).
- **9:16:** todo centrado, para que se vea bien en el recuadro del perfil y completo al abrirlo. Respetar los márgenes de TikTok, IG, YT y FB. Nada le tapa ni le corta la cara a Juan.
- **Portada:** el primer cuadro nunca puede ser azul vacío ni blanco. Usa `videoCoverMilliseconds` de 1000 a 2000.
- **Flyers e imágenes (regla nueva, 30 dic 2026):** nada de imagen quieta al inicio. Todo reel arranca con movimiento, la cara de Juan o una frase fuerte en el PRIMER segundo. Los flyers de "Hoy juega"/resultados van mejor en historias o carrusel, o con la voz de Juan desde el segundo 1. Los datos mostraron que con imagen quieta se iba el 65-79 % de la gente en 3 s.
- **Jugadores:** sale su foto cuando Juan lo nombra. No descargar fotos de jugadores: pídeselas a Juan con tiempo.
- **Niños:** son los protagonistas de las coberturas, pero sus caras se difuminan si se ven de frente. No nombrar ni etiquetar menores. Las fotos de Juan van al final.
- **Patrocinantes:** logos grandes, o 8 s de flyers a pantalla completa. Cegarra Professional Service siempre, más uno que rota.
- **Videos de iPhone:** vienen en HDR (HLG). Hay que convertirlos con tonemap:
  `zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`
- **Notas de jugadores, mapas de calor y estadísticas:** de SofaScore.

## Publicación (Metricool, hora de Florida America/New_York)
- **Instagram siempre desde la marca 8284105 (@cegarrajuan81)**, con `dimecegarra` de colaborador más los que Juan diga (máximo 5).
- **Marca 8032970 (Dímelo Cegarra TV):**
  1. Una publicación con FB REEL + TikTok (con título) + YouTube short (público, SPORTS, madeForKids false).
  2. Un FB POST un minuto después, para que salga en el muro.
- **Para subir un archivo:**
  1. Cópialo a `media/` del repo, haz commit y push.
  2. Espera unos 80 s y usa `https://dimelocegarratv.com/media/NOMBRE`.
  3. Después de programar, haz `git rm -r media`, commit y push.
  - Si el archivo pasa de 100 MB, recodifícalo antes.
- **Descripción:**
  - Gancho y contexto.
  - Pregunta concreta.
  - "Dímelo en los comentarios 👇".
  - "Dale like, comparte y suscríbete, que es gratis".
  - 🌐 dimelocegarratv.com
  - @dimecegarra @cegarrajuan81
- **Datos y horarios:** verificados en 2 fuentes, nunca de memoria. Las horas van en ET.
- **Confidencial:** lo que el organizador del YWC contó en confianza no se publica.

## Estructura 2027 (aprobada el 30 dic 2026)
- El centro es Juan: su cara, su voz y su opinión de coach (30-60 s). Es el formato que más retiene (31-42 % de salida en 3 s, 15-21 s de visionado medio).
- Historias con lección de fútbol formativo (tipo "Se quedó sin Mundial por culpa de su papá"): se comparten.
- Juan NO puede grabar un reel diario: planificar pocas grabaciones bien aprovechadas, y meter los capítulos de "¿De quién es el sueño?".
- Cerrar pidiendo que lo manden por mensaje ("Mándaselo a ese papá que…"), además del CTA de siempre.

## Cápsulas "¿Sabías que...?"
- Temas de noticia fresca.
- Arrancan con la foto del jugador y "¿Sabías que...?" encima, no con un intro repetido.
- **Cierre fijo:**
  - Una pregunta + "Dímelo en los comentarios".
  - "Si te gusta este contenido, dale like y suscríbete, que es gratis".
  - "Soy Juan Cegarra, y esto es ¿Sabías que...?, en Dímelo Cegarra TV".

## Estudio
- **Luz:** una Neewer de lado al 15 % (4500K), la otra apagada, las luces del techo apagadas y las moradas del fondo encendidas. Look "un poquito cinematográfico".
- **Doble cámara:** la EMEET de frente graba en OBS. El iPhone va en trípode a su derecha a 45° (marcas de cinta en el trípode), vertical y con HDR apagado. Juan da una palmada para sincronizar y en la edición se alternan los planos.
