 
<!doctype html> 
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#0b111b">
<title>GOLD MASTER AI</title>
<style>
:root{--bg:#0b111b;--p:#142132;--line:#2a3c52;--muted:#91a4bb;--txt:#eef4fb;--gold:#e0b44c;--green:#28c58a;--red:#ff6475;--blue:#5c9cff}
*{box-sizing:border-box}
body{margin:0;background:radial-gradient(ellipse at 50% -20%,#20344d,#0b111b 60%);color:var(--txt);font:14px system-ui,Arial}
.wrap{max-width:1150px;margin:auto;padding:14px}
.top{display:flex;justify-content:space-between;align-items:center;padding:8px 0 18px;gap:10px}
.brand{display:flex;align-items:center;gap:10px}
.logo{width:42px;height:42px;border-radius:13px;background:linear-gradient(145deg,#f2d17b,#9b6d16);display:grid;place-items:center;color:#111827;font-size:24px;font-weight:900}
.brand h1{font-size:17px;margin:0}
.brand small{display:block;color:var(--muted);font-size:10px;letter-spacing:1.4px}
.pill{border:1px solid #806b35;color:#f1d27c;background:#302817;border-radius:30px;padding:7px 10px;font-size:10px;font-weight:bold}
.panel{background:linear-gradient(145deg,#142132,#101b29);border:1px solid var(--line);border-radius:16px;padding:15px;margin-bottom:14px;box-shadow:0 12px 30px #0002}
h2{font-size:15px;margin:0 0 12px}
.muted,.note{color:var(--muted)}
.note{font-size:11px;line-height:1.5}
.grid{display:grid;grid-template-columns:1.4fr .9fr;gap:14px}
.controls{display:grid;grid-template-columns:1fr 1fr auto;gap:9px;margin-bottom:13px}
select,button,.filebtn{background:#1b2b40;color:var(--txt);border:1px solid #30465f;border-radius:10px;padding:11px;font:inherit;min-width:0}
button{font-weight:700;cursor:pointer}
.primary{background:linear-gradient(120deg,#d7a83f,#f0ce77);color:#111827;border:0}
.filebtn{display:flex;justify-content:center;align-items:center;font-size:12px;font-weight:bold;cursor:pointer}
input[type=file]{display:none}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:9px}
.stat{background:#0d1826;border:1px solid #23364c;border-radius:12px;padding:11px}
.stat small{display:block;color:var(--muted);font-size:10px;text-transform:uppercase}
.stat strong{display:block;font-size:17px;margin-top:7px}
.charthead,.sectiontitle{display:flex;justify-content:space-between;align-items:center;gap:8px}
.chartbox{height:300px;background:#0b1420;border:1px solid #203147;border-radius:12px;overflow:hidden}
canvas{width:100%;height:100%;display:block}
.legend{display:flex;gap:12px;flex-wrap:wrap;color:var(--muted);font-size:10px;margin-top:8px}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:4px}
.rows{display:grid;gap:10px}
.row{display:flex;justify-content:space-between;gap:8px;padding-bottom:9px;border-bottom:1px solid #24364a}
.row:last-child{border:0;padding:0}
.row span:first-child{color:var(--muted)}
.signal{font-size:23px;font-weight:850;margin:7px 0}
.wait{color:#f1c96d}
.buy{color:var(--green)}
.sell{color:var(--red)}
.badge{font-size:10px;font-weight:bold;border-radius:30px;padding:5px 8px;background:#26374b;color:#cbd8e7}
.bottom{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.bottom button{font-size:11px;padding:11px 4px}
.foot{text-align:center;color:#71849a;font-size:10px;padding:8px 0 22px}
@media(max-width:760px){.grid{grid-template-columns:1fr}.wrap{padding:11px}.chartbox{height:255px}.controls{grid-template-columns:1fr 1fr}.filebtn{grid-column:1/-1}.panel{padding:13px}.stat{padding:9px 7px}.stat strong{font-size:15px}}
</style>
</head>
<body>
<main class="wrap">

<header class="top">
 <div class="brand">
  <div class="logo">✦</div>
  <div><h1>GOLD MASTER AI</h1><small>MARKET ANALYSIS TERMINAL</small></div>
 </div>
 <div class="pill" id="connection">● CONNECTING</div>
</header>

<section class="panel">
 <div class="sectiontitle"><h2>Market overview</h2><span class="badge">LIVE DATA BRIDGE</span></div>
 <div class="controls">
  <select id="market">
   <option>XAUUSD</option><option>EURUSD</option><option>GBPUSD</option>
   <option>USDJPY</option><option>USDCHF</option><option>AUDUSD</option>
   <option>USDCAD</option><option>NZDUSD</option><option>EURJPY</option><option>GBPJPY</option>
  </select>
  <select id="tf">
   <option>M15</option><option>M30</option><option selected>H1</option><option>H4</option>
  </select>
  <button class="primary" id="analyze">Refresh data</button>
  <label class="filebtn" for="csv">＋ Import candle CSV</label>
  <input id="csv" type="file" accept=".csv">
 </div>
 <div class="stats">
  <div class="stat"><small>Last close</small><strong id="price">—</strong></div>
  <div class="stat"><small>RSI (14)</small><strong id="rsi">—</strong></div>
  <div class="stat"><small>Trend EMA20/50</small><strong id="trend">—</strong></div>
 </div>
</section>

<div class="grid">
 <div>
  <section class="panel">
   <div class="charthead"><h2>Price action</h2><span class="muted" id="chartlabel">Waiting for data</span></div>
   <div class="chartbox"><canvas id="chart"></canvas></div>
   <div class="legend">
    <span><i class="dot" style="background:#28c58a"></i>Bull</span>
    <span><i class="dot" style="background:#ff6475"></i>Bear</span>
    <span><i class="dot" style="background:#e0b44c"></i>EMA20</span>
    <span><i class="dot" style="background:#5c9cff"></i>EMA50</span>
   </div>
  </section>
  <section class="panel">
   <h2>Market structure</h2>
   <div class="rows">
    <div class="row"><span>Recent support</span><b id="support">—</b></div>
    <div class="row"><span>Recent resistance</span><b id="resistance">—</b></div>
    <div class="row"><span>Structure</span><b id="structure">—</b></div>
    <div class="row"><span>ATR (14)</span><b id="atr">—</b></div>
   </div>
  </section>
 </div>

 <div>
  <section class="panel">
   <h2>AI market analysis</h2>
   <div class="muted" style="font-size:10px">ANALYSIS ENGINE STATUS</div>
   <div id="signal" class="signal wait">WAIT FOR SETUP</div>
   <div class="stats" style="margin:10px 0">
    <div class="stat"><small>BUY condition</small><strong class="wait">WAITING</strong></div>
    <div class="stat"><small>SELL condition</small><strong class="wait">WAITING</strong></div>
    <div class="stat"><small>Risk : Reward</small><strong>—</strong></div>
   </div>
   <p class="note" id="reason">Waiting for live market data. The BUY/SELL analysis engine is not connected yet.</p>
   <div class="rows">
    <div class="row"><span>Direction</span><b id="direction">—</b></div>
    <div class="row"><span>Momentum</span><b id="momentum">—</b></div>
    <div class="row"><span>Breakout watch</span><b id="breakout">—</b></div>
   </div>
  </section>

  <section class="panel">
   <h2>Trade plan preview</h2>
   <div class="rows">
    <div class="row"><span>Entry reference</span><b>—</b></div>
    <div class="row"><span>Stop loss reference</span><b>—</b></div>
    <div class="row"><span>Target reference</span><b>—</b></div>
   </div>
   <p class="note">Trade levels will appear after the analysis engine is implemented and tested. No orders are placed.</p>
  </section>

  <section class="panel">
   <h2>Workspace</h2>
   <div class="bottom">
    <button id="reset">Clear data</button>
    <button id="export">Export data</button>
    <button id="help">CSV format</button>
   </div>
   <p class="note" id="status" style="margin-top:12px">Connecting to GOLD MASTER AI server...</p>
  </section>
 </div>
</div>

<div class="foot">GOLD MASTER AI · MT5 DATA CONNECTION · READ ONLY · NO AUTOMATIC TRADING</div>
</main>

<script>
const API="https://gold-master-ai-8fhn.onrender.com/api/mt5/latest-data";
const $=id=>document.getElementById(id);
let bars=[];
let source="none";
let latestReport={};

function ema(values,n){
 const k=2/(n+1);
 let result=[],v=values[0];
 values.forEach((x,i)=>{v=i?x*k+v*(1-k):x;result.push(v)});
 return result;
}

function rsi(values,n=14){
 if(values.length<=n)return 0;
 let gains=0,losses=0;
 for(let i=values.length-n;i<values.length;i++){
  const d=values[i]-values[i-1];
  if(d>0)gains+=d;else losses-=d;
 }
 if(losses===0)return 100;
 return 100-100/(1+gains/losses);
}

function draw(e20=[],e50=[]){
 const cv=$("chart"),rect=cv.getBoundingClientRect();
 if(!rect.width||!rect.height)return;
 const d=window.devicePixelRatio||1;
 cv.width=rect.width*d;cv.height=rect.height*d;
 const c=cv.getContext("2d");
 c.scale(d,d);
 const w=rect.width,h=rect.height;
 c.fillStyle="#0b1420";c.fillRect(0,0,w,h);
 if(!bars.length){
  c.fillStyle="#91a4bb";c.font="13px sans-serif";
  c.fillText("Waiting for MT5 candles...",20,35);return;
 }
 const lo=Math.min(...bars.map(x=>x.low));
 const hi=Math.max(...bars.map(x=>x.high));
 const range=hi-lo||1;
 const p={l:8,r:48,t:12,b:18};
 const Y=v=>p.t+(hi-v)/range*(h-p.t-p.b);
 const step=(w-p.l-p.r)/bars.length;
 c.strokeStyle="#1b2a3b";
 for(let j=0;j<5;j++){
  const y=p.t+j*(h-p.t-p.b)/4;
  c.beginPath();c.moveTo(p.l,y);c.lineTo(w-p.r,y);c.stroke();
  c.fillStyle="#8193a8";c.font="9px sans-serif";
  c.fillText((hi-j*range/4).toFixed(2),w-p.r+3,y+3);
 }
 bars.forEach((x,i)=>{
  const xx=p.l+i*step+step/2;
  const up=x.close>=x.open;
  c.strokeStyle=up?"#28c58a":"#ff6475";
  c.fillStyle=c.strokeStyle;
  c.beginPath();c.moveTo(xx,Y(x.high));c.lineTo(xx,Y(x.low));c.stroke();
  const top=Y(Math.max(x.open,x.close));
  const bottom=Y(Math.min(x.open,x.close));
  c.fillRect(xx-Math.max(1,step*.27),top,Math.max(2,step*.54),Math.max(1,bottom-top));
 });
 function line(values,color){
  if(!values.length)return;
  c.strokeStyle=color;c.lineWidth=1.5;c.beginPath();
  values.forEach((v,i)=>{
   const x=p.l+i*step+step/2;
   if(i)c.lineTo(x,Y(v));else c.moveTo(x,Y(v));
  });
  c.stroke();
 }
 line(e20,"#e0b44c");line(e50,"#5c9cff");
}

function showNoData(message){
 bars=[];
 $("connection").textContent="● NO LIVE DATA";
 $("connection").style.color="#f1c96d";
 $("price").textContent="—";$("rsi").textContent="—";
 $("trend").textContent="—";$("support").textContent="—";
 $("resistance").textContent="—";$("structure").textContent="—";
 $("atr").textContent="—";$("direction").textContent="—";
 $("momentum").textContent="—";$("breakout").textContent="—";
 $("signal").textContent="WAIT FOR SETUP";
 $("signal").className="signal wait";
 $("reason").textContent=message;
 $("chartlabel").textContent=$("market").value+" · "+$("tf").value+" · no live candles";
 $("status").textContent=message;
 draw();
}

function displayBars(data){
 if(!Array.isArray(data)||data.length<55){
  showNoData("Not enough live candles. At least 55 candles are needed for the dashboard indicators.");
  return;
 }
 bars=data.map(x=>({
  time:x.time,
  open:Number(x.open),
  high:Number(x.high),
  low:Number(x.low),
  close:Number(x.close)
 })).filter(x=>[x.open,x.high,x.low,x.close].every(Number.isFinite));

 if(bars.length<55){
  showNoData("The server data did not contain enough valid candles.");
  return;
 }
 source="live";
 analyze();
}

function analyze(){
 if(bars.length<55){
  showNoData("Waiting for at least 55 candles.");
  return;
 }
 const closes=bars.map(x=>x.close);
 const e20=ema(closes,20),e50=ema(closes,50);
 const n=bars.length,price=closes[n-1];
 const rr=rsi(closes);
 const tail=bars.slice(-20);
 const support=Math.min(...tail.map(x=>x.low));
 const resistance=Math.max(...tail.map(x=>x.high));
 const atr=bars.slice(-14).reduce((s,x)=>s+(x.high-x.low),0)/14;
 const trend=e20[n-1]>e50[n-1]?"Bullish":e20[n-1]<e50[n-1]?"Bearish":"Neutral";
 const momentum=rr>55?"Positive":rr<45?"Negative":"Neutral";
 const structure=closes[n-1]>closes[n-5]?"Higher short-term close":"Lower short-term close";
 const previous=bars.slice(-6,-1);
 const priorHigh=Math.max(...previous.map(x=>x.high));
 const priorLow=Math.min(...previous.map(x=>x.low));
 const breakout=price>priorHigh?"Potential range breakout":price<priorLow?"Potential range breakdown":"No range break";

 $("price").textContent=price.toFixed(2);
 $("rsi").textContent=rr.toFixed(1);
 $("trend").textContent=trend;
 $("trend").style.color=trend==="Bullish"?"#28c58a":trend==="Bearish"?"#ff6475":"#f1c96d";
 $("support").textContent=support.toFixed(2);
 $("resistance").textContent=resistance.toFixed(2);
 $("structure").textContent=structure;
 $("atr").textContent=atr.toFixed(2);
 $("direction").textContent=trend;
 $("momentum").textContent=momentum;
 $("breakout").textContent=breakout;

 $("signal").textContent="WAIT FOR SETUP";
 $("signal").className="signal wait";
 $("reason").textContent="Live candles received. The market-structure and pullback BUY/SELL engine is not implemented yet. Do not use these indicators alone as a trade signal.";
 $("chartlabel").textContent=$("market").value+" · "+$("tf").value+" · "+source.toUpperCase()+" MT5 DATA";
 $("status").textContent="Receiving "+bars.length+" candles from MT5. Read-only connection.";
 latestReport={symbol:$("market").value,timeframe:$("tf").value,price,rsi:rr,trend,support,resistance,atr,source};
 draw(e20,e50);
}

async function refreshData(){
 const symbol=$("market").value;
 const tf=$("tf").value;
 if(symbol!=="XAUUSD"){
  source="none";
  showNoData("Your MT5 bridge currently sends XAUUSD only. "+symbol+" live data is not connected yet.");
  return;
 }
 try{
  $("connection").textContent="● CHECKING SERVER";
  const response=await fetch(API,{cache:"no-store"});
  if(!response.ok)throw new Error("Server returned HTTP "+response.status);
  const result=await response.json();
  if(!result.available||!result.market_data){
   source="none";
   showNoData("Server is online, but it has not received MT5 market data yet. Check that MT5 is running and the market is open.");
   return;
  }
  const market=result.market_data;
  if(market.symbol!==symbol){
   showNoData("The server is receiving "+market.symbol+", not "+symbol+".");
   return;
  }
  const key="PERIOD_"+tf;
  const candles=market.timeframes&&market.timeframes[key];
  if(!candles){
   showNoData("No "+tf+" candles were found in the MT5 data.");
   return;
  }
  $("connection").textContent="● SERVER DATA RECEIVED";
  $("connection").style.color="#6ce1b2";
  displayBars(candles);
 }catch(error){
  $("connection").textContent="● CONNECTION ERROR";
  $("connection").style.color="#ff6475";
  showNoData("Could not reach the server: "+error.message+". The Render service may be starting or sleeping.");
 }
}

$("analyze").onclick=refreshData;
$("market").onchange=refreshData;
$("tf").onchange=refreshData;

$("reset").onclick=()=>{
 source="none";
 showNoData("Dashboard cleared. Waiting for live MT5 data.");
};

$("help").onclick=()=>{
 alert("CSV columns: time,open,high,low,close. Oldest candle first.");
};

$("csv").onchange=async event=>{
 const file=event.target.files[0];
 if(!file)return;
 try{
  const lines=(await file.text()).trim().split(/\r?\n/);
  const header=lines.shift().split(",").map(x=>x.trim().toLowerCase());
  const index=k=>header.indexOf(k);
  ["open","high","low","close"].forEach(k=>{
   if(index(k)<0)throw Error("Missing column "+k);
  });
  const data=lines.map(line=>{
   const a=line.split(",");
   return {time:a[index("time")]||"",open:+a[index("open")],high:+a[index("high")],low:+a[index("low")],close:+a[index("close")]};
  }).filter(x=>[x.open,x.high,x.low,x.close].every(Number.isFinite));
  if(data.length<55)throw Error("At least 55 valid candles are needed.");
  source="csv";
  $("connection").textContent="● CSV DATA";
  displayBars(data);
  $("status").textContent="Imported "+data.length+" candles from "+file.name+". CSV is not live broker data.";
 }catch(error){alert(error.message);}
};

$("export").onclick=()=>{
 const blob=new Blob([JSON.stringify(latestReport,null,2)],{type:"application/json"});
 const link=document.createElement("a");
 link.href=URL.createObjectURL(blob);
 link.download="gold-master-analysis.json";
 link.click();
 URL.revokeObjectURL(link.href);
};

refreshData();
setInterval(refreshData,10000);
window.addEventListener("resize",()=>{if(bars.length)analyze();else draw();});
</script>
</body>
</html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#0b111b">
<title>GOLD MASTER AI</title>
<style>
:root{--bg:#0b111b;--p:#142132;--line:#2a3c52;--muted:#91a4bb;--txt:#eef4fb;--gold:#e0b44c;--green:#28c58a;--red:#ff6475;--blue:#5c9cff}
*{box-sizing:border-box}
body{margin:0;background:radial-gradient(ellipse at 50% -20%,#20344d,#0b111b 60%);color:var(--txt);font:14px system-ui,Arial}
.wrap{max-width:1150px;margin:auto;padding:14px}
.top{display:flex;justify-content:space-between;align-items:center;padding:8px 0 18px;gap:10px}
.brand{display:flex;align-items:center;gap:10px}
.logo{width:42px;height:42px;border-radius:13px;background:linear-gradient(145deg,#f2d17b,#9b6d16);display:grid;place-items:center;color:#111827;font-size:24px;font-weight:900}
.brand h1{font-size:17px;margin:0}
.brand small{display:block;color:var(--muted);font-size:10px;letter-spacing:1.4px}
.pill{border:1px solid #806b35;color:#f1d27c;background:#302817;border-radius:30px;padding:7px 10px;font-size:10px;font-weight:bold}
.panel{background:linear-gradient(145deg,#142132,#101b29);border:1px solid var(--line);border-radius:16px;padding:15px;margin-bottom:14px;box-shadow:0 12px 30px #0002}
h2{font-size:15px;margin:0 0 12px}
.muted,.note{color:var(--muted)}
.note{font-size:11px;line-height:1.5}
.grid{display:grid;grid-template-columns:1.4fr .9fr;gap:14px}
.controls{display:grid;grid-template-columns:1fr 1fr auto;gap:9px;margin-bottom:13px}
select,button,.filebtn{background:#1b2b40;color:var(--txt);border:1px solid #30465f;border-radius:10px;padding:11px;font:inherit;min-width:0}
button{font-weight:700;cursor:pointer}
.primary{background:linear-gradient(120deg,#d7a83f,#f0ce77);color:#111827;border:0}
.filebtn{display:flex;justify-content:center;align-items:center;font-size:12px;font-weight:bold;cursor:pointer}
input[type=file]{display:none}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:9px}
.stat{background:#0d1826;border:1px solid #23364c;border-radius:12px;padding:11px}
.stat small{display:block;color:var(--muted);font-size:10px;text-transform:uppercase}
.stat strong{display:block;font-size:17px;margin-top:7px}
.charthead,.sectiontitle{display:flex;justify-content:space-between;align-items:center;gap:8px}
.chartbox{height:300px;background:#0b1420;border:1px solid #203147;border-radius:12px;overflow:hidden}
canvas{width:100%;height:100%;display:block}
.legend{display:flex;gap:12px;flex-wrap:wrap;color:var(--muted);font-size:10px;margin-top:8px}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:4px}
.rows{display:grid;gap:10px}
.row{display:flex;justify-content:space-between;gap:8px;padding-bottom:9px;border-bottom:1px solid #24364a}
.row:last-child{border:0;padding:0}
.row span:first-child{color:var(--muted)}
.signal{font-size:23px;font-weight:850;margin:7px 0}
.wait{color:#f1c96d}
.buy{color:var(--green)}
.sell{color:var(--red)}
.badge{font-size:10px;font-weight:bold;border-radius:30px;padding:5px 8px;background:#26374b;color:#cbd8e7}
.bottom{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.bottom button{font-size:11px;padding:11px 4px}
.foot{text-align:center;color:#71849a;font-size:10px;padding:8px 0 22px}
@media(max-width:760px){.grid{grid-template-columns:1fr}.wrap{padding:11px}.chartbox{height:255px}.controls{grid-template-columns:1fr 1fr}.filebtn{grid-column:1/-1}.panel{padding:13px}.stat{padding:9px 7px}.stat strong{font-size:15px}}
</style>
</head>
<body>
<main class="wrap">

<header class="top">
 <div class="brand">
  <div class="logo">✦</div>
  <div><h1>GOLD MASTER AI</h1><small>MARKET ANALYSIS TERMINAL</small></div>
 </div>
 <div class="pill" id="connection">● CONNECTING</div>
</header>

<section class="panel">
 <div class="sectiontitle"><h2>Market overview</h2><span class="badge">LIVE DATA BRIDGE</span></div>
 <div class="controls">
  <select id="market">
   <option>XAUUSD</option><option>EURUSD
