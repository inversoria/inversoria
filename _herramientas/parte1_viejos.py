import json, html, os, sys
OUT = sys.argv[1]
SITE = "https://www.inversoria.net/"
ARTS = []

def art(slug, cat, title, desc, date, minutes, body):
    ARTS.append(dict(slug=slug, cat=cat, title=title, desc=desc, date=date, minutes=minutes, body=body))

art("subida-de-tipos", "Bancos centrales",
 "¿Qué pasa cuando un banco central sube los tipos de interés?",
 "Hipotecas, ahorro, bolsa y divisas: así se nota en tu bolsillo y en los mercados una subida de tipos de la Fed o del BCE.",
 "2026-12-12", 6, """
<p>Cuando la Reserva Federal (Fed) o el Banco Central Europeo (BCE) suben los tipos de interés, la noticia abre todos los informativos. Pero, ¿qué cambia de verdad para ti? Lo explicamos paso a paso, sin tecnicismos.</p>

<h2>Qué es exactamente «el tipo de interés»</h2>
<p>Los bancos centrales fijan el precio al que los bancos pueden pedir o dejar dinero a muy corto plazo. En la zona euro, la referencia más vigilada es la <strong>facilidad de depósito</strong> del BCE; en Estados Unidos, el <strong>rango de los fondos federales</strong> de la Fed. A partir de ese precio se construyen casi todos los demás: el de los préstamos, el de las hipotecas o el que te paga un depósito.</p>

<h2>Por qué los suben</h2>
<p>El objetivo principal es <strong>controlar la inflación</strong>. Si el dinero se encarece, las familias y las empresas piden menos préstamos, gastan algo menos y la presión sobre los precios se reduce. El BCE y la Fed tienen como meta una inflación cercana al <strong>2 %</strong> a medio plazo.</p>

<div class="box">
  <div class="kicker">La idea clave</div>
  <p>Subir tipos es como pisar el freno de la economía: reduce la inflación, pero si se frena demasiado se puede enfriar el crecimiento y el empleo.</p>
</div>

<h2>Cómo te afecta</h2>
<h3>1. Hipotecas y préstamos</h3>
<p>Si tienes una <strong>hipoteca variable</strong>, tu cuota sube en la siguiente revisión, porque el Euríbor suele moverse en la misma dirección que los tipos del BCE (lo explicamos en <a href="euribor-hipoteca.html">este análisis sobre el Euríbor</a>). Las hipotecas nuevas y los préstamos personales también se encarecen. Si tu hipoteca es <strong>fija</strong>, tu cuota no cambia.</p>

<h3>2. Ahorro</h3>
<p>La parte buena: los <strong>depósitos, cuentas remuneradas y letras del Tesoro</strong> pasan a pagar más. Eso sí, los bancos tardan más en subir lo que te pagan que lo que te cobran.</p>

<h3>3. Bolsa</h3>
<p>Las subidas de tipos suelen sentar mal a la bolsa por dos motivos:</p>
<ul>
  <li>Las empresas pagan más por su deuda, lo que reduce sus beneficios.</li>
  <li>Si un bono «sin riesgo» paga más, muchos inversores exigen más rentabilidad a las acciones, y eso presiona a la baja sus precios. Las tecnológicas y las empresas de crecimiento, cuyo valor depende de beneficios futuros lejanos, suelen ser las más sensibles.</li>
</ul>
<p>Los bancos, en cambio, a veces se benefician porque ganan más con la diferencia entre lo que cobran y lo que pagan.</p>

<h3>4. Bonos</h3>
<p>Cuando suben los tipos, <strong>los bonos que ya existen bajan de precio</strong>, porque los nuevos se emiten pagando más. Es una relación inversa: tipos arriba, precio de los bonos abajo.</p>

<h3>5. Divisas</h3>
<p>Una moneda cuyo banco central sube tipos suele atraer capital y <strong>apreciarse</strong>. Si la Fed sube más que el BCE, lo normal es que el dólar gane fuerza frente al euro.</p>

<h2>Lo que de verdad mueve al mercado: la sorpresa</h2>
<p>Los mercados se anticipan. Si todo el mundo espera una subida de 0,25 puntos y llega exactamente eso, el efecto suele ser pequeño. Lo que provoca movimientos bruscos es <strong>la sorpresa</strong>: una subida mayor de lo esperado, o un mensaje del banco central sobre lo que hará en las próximas reuniones. Por eso en InversorIA marcamos como <strong>alerta</strong> las decisiones de tipos y te mostramos en la pestaña <a href="../#semana">«Esta semana»</a> cuándo se reúnen la Fed y el BCE.</p>

<h2>En resumen</h2>
<ul>
  <li>Suben los tipos → se encarecen hipotecas variables y préstamos.</li>
  <li>El ahorro en depósitos y letras paga más.</li>
  <li>La bolsa y los bonos suelen sufrir, sobre todo si la subida sorprende.</li>
  <li>La moneda de ese país tiende a fortalecerse.</li>
</ul>
""")

art("euribor-hipoteca", "Hipotecas",
 "Euríbor: qué es y cuánto puede cambiar tu hipoteca",
 "Qué es el Euríbor, por qué sube o baja y un ejemplo con números de cuánto cambia la cuota de una hipoteca variable.",
 "2026-12-12", 5, """
<p>Si tienes una hipoteca variable en España, hay un número que decide cuánto pagas cada mes: el <strong>Euríbor</strong>. Te explicamos qué es, de qué depende y cuánto puede variar tu cuota, con un ejemplo real de cálculo.</p>

<h2>Qué es el Euríbor</h2>
<p>El Euríbor (<em>Euro Interbank Offered Rate</em>) es el tipo de interés de referencia al que los bancos de la zona euro se prestan dinero entre sí. Lo publica cada día hábil el <strong>European Money Markets Institute (EMMI)</strong> para varios plazos, pero en las hipotecas españolas se usa casi siempre el <strong>Euríbor a 12 meses</strong>.</p>

<h2>Cómo se calcula tu cuota</h2>
<p>En una hipoteca variable, el tipo que pagas es:</p>
<div class="box">
  <div class="kicker">La fórmula</div>
  <p><strong>Tipo de tu hipoteca = Euríbor 12 meses + diferencial</strong></p>
  <p>El diferencial es fijo y lo pactaste con el banco al firmar (por ejemplo, +0,60 %). El Euríbor cambia, y tu cuota se actualiza en cada <strong>revisión</strong>, normalmente cada 6 o 12 meses.</p>
</div>

<h2>Ejemplo con números</h2>
<p>Hipoteca de <strong>150.000 €</strong> a <strong>25 años</strong>, con un diferencial de <strong>+0,60 %</strong>. Cuota mensual según el Euríbor:</p>
<table>
  <thead><tr><th>Euríbor 12 m</th><th class="n">Tipo total</th><th class="n">Cuota mensual</th></tr></thead>
  <tbody>
    <tr><td>2,00 %</td><td class="n">2,60 %</td><td class="n">680,50 €</td></tr>
    <tr><td>2,50 %</td><td class="n">3,10 %</td><td class="n">719,14 €</td></tr>
    <tr><td>3,00 %</td><td class="n">3,60 %</td><td class="n">759,00 €</td></tr>
  </tbody>
</table>
<p>Es decir: en este ejemplo, <strong>cada punto que sube el Euríbor encarece la cuota unos 78 € al mes</strong>, más de 900 € al año. Cuanto mayor sea el capital pendiente y más años queden, mayor es el efecto.</p>
<p style="font-size:.9rem;color:var(--muted)">Cálculo con el sistema de amortización francés (cuota constante), el habitual en España, suponiendo que el tipo se mantiene durante todo el plazo. Es un ejemplo ilustrativo: tu cuota real depende de tu capital pendiente, plazo restante y condiciones.</p>

<h2>Por qué sube o baja el Euríbor</h2>
<p>El Euríbor se mueve sobre todo por lo que el mercado <strong>espera que haga el BCE</strong> en los próximos meses. Si se descuenta que el BCE subirá tipos, el Euríbor sube antes incluso de que lo haga; si se esperan bajadas, cae. Por eso conviene seguir de cerca las reuniones del BCE y los datos de inflación de la eurozona, que aparecen en nuestra pestaña <a href="../#semana">«Esta semana»</a>. Si quieres entender el mecanismo completo, lee <a href="subida-de-tipos.html">qué pasa cuando un banco central sube los tipos</a>.</p>

<h2>¿Y si tengo hipoteca fija?</h2>
<p>Con una hipoteca fija tu cuota no cambia, suba o baje el Euríbor. Las hipotecas <strong>mixtas</strong> tienen unos años a tipo fijo y luego pasan a variable referenciada al Euríbor.</p>

<h2>Dónde consultarlo</h2>
<p>El valor oficial lo publica el EMMI, y el Banco de España publica la media mensual, que es la que usan la mayoría de los bancos para revisar las hipotecas. En InversorIA te avisamos de los movimientos importantes de tipos en la pestaña de Noticias.</p>
""")

art("calendario-economico", "Cómo leer el mercado",
 "Calendario económico: los datos que mueven la bolsa y cómo leerlos",
 "IPC, empleo, PIB, PMI y bancos centrales: qué mide cada dato, por qué importa y por qué lo que cuenta es la sorpresa frente a lo esperado.",
 "2026-12-12", 6, """
<p>Cada semana se publican decenas de datos económicos, pero solo unos pocos son capaces de mover la bolsa en minutos. En nuestra pestaña <a href="../#semana">«Esta semana»</a> los tienes ordenados por día y hora. Aquí te explicamos cuáles son los importantes y cómo interpretarlos.</p>

<h2>La regla de oro: dato frente a previsión</h2>
<p>Antes de cada publicación, los analistas hacen una <strong>previsión</strong> (el «consenso»). El mercado ya ha descontado ese número, así que lo que mueve los precios no es si el dato es bueno o malo, sino <strong>cuánto se desvía de lo esperado</strong>.</p>
<div class="box">
  <div class="kicker">Ejemplo</div>
  <p>Si se espera que el IPC suba un 3,0 % y sale un 3,4 %, es una sorpresa al alza: el mercado pensará que el banco central tendrá que subir tipos, y la bolsa y los bonos suelen caer. Si sale justo un 3,0 %, puede que no pase casi nada.</p>
</div>

<h2>Los datos que más importan</h2>

<h3>Inflación: IPC y PCE</h3>
<p>El <strong>IPC</strong> mide cuánto suben los precios de una cesta de bienes y servicios. En EE. UU., además, la Fed vigila el <strong>PCE</strong>, su indicador de inflación preferido. Se mira mucho la inflación <strong>subyacente</strong>, que excluye energía y alimentos frescos por ser muy volátiles. Más inflación de la esperada = más presión para subir tipos.</p>

<h3>Empleo</h3>
<p>En EE. UU., el informe de empleo (las <strong>nóminas no agrícolas</strong>, la tasa de paro y los salarios) se publica normalmente el primer viernes de cada mes y es uno de los datos más seguidos del mundo. En España, la <strong>afiliación a la Seguridad Social y el paro registrado</strong> se publican a principios de mes, y la <strong>EPA</strong> cada trimestre.</p>

<h3>Crecimiento: PIB</h3>
<p>El <strong>PIB</strong> mide cuánto crece la economía en un trimestre. Hay una primera estimación («avance») y revisiones posteriores. Un PIB negativo dos trimestres seguidos se suele llamar recesión técnica.</p>

<h3>Encuestas adelantadas: PMI</h3>
<p>Los <strong>PMI</strong> preguntan a los directivos de compras cómo va su actividad. Por encima de <strong>50</strong> indica expansión y por debajo, contracción. Gustan mucho porque salen antes que los datos oficiales.</p>

<h3>Bancos centrales</h3>
<p>Las reuniones de la <strong>Fed</strong> (ocho al año) y del <strong>BCE</strong> son las citas más importantes del calendario. Importa la decisión, pero a veces importa más la rueda de prensa posterior y las pistas sobre lo que harán después.</p>

<h3>Resultados empresariales</h3>
<p>En temporada de resultados, las cuentas de las grandes empresas (y sobre todo sus <strong>previsiones</strong> para los próximos trimestres) pueden mover índices enteros, especialmente las grandes tecnológicas.</p>

<h2>Cómo usar nuestro calendario</h2>
<ul>
  <li>Las citas marcadas como <strong>importancia alta</strong> son las que más suelen mover el mercado.</li>
  <li>Las horas están en <strong>horario de Madrid</strong>. Muchos datos de EE. UU. salen a las 14:30.</li>
  <li>En la nota de cada cita verás, cuando está disponible, la previsión y el dato anterior.</li>
  <li>Cuando se publica un dato relevante, lo recogemos en la pestaña de <a href="../#noticias">Noticias</a>.</li>
</ul>
""")

