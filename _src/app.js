(function(){
var PHONE = "996700483237";
var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
function today(){
  try{
    var w = new Intl.DateTimeFormat("en-GB",{timeZone:"Asia/Bishkek",weekday:"short"}).format(new Date());
    return ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"].indexOf(w);
  }catch(e){ return (new Date().getDay()+6)%7; }
}
var d = today();
var key = (d===0||d===2||d===4) ? "mwf" : (d===1||d===3||d===5) ? "tts" : "";
document.querySelectorAll("[data-days]").forEach(function(c){ c.classList.toggle("today", c.getAttribute("data-days")===key); });
document.querySelectorAll("table.hours tr").forEach(function(r,i){ r.classList.toggle("today", i===d); });
var note = document.querySelector("[data-today-note]");
if (note) note.innerHTML = key ? "Сегодня <b>" + (key==="mwf" ? "Пн, Ср, Пт" : "Вт, Чт, Сб") + "</b>: подсвечены сегодняшние тренировки." : "Сегодня <b>воскресенье</b>: групповых тренировок нет, тренажёрный зал открыт с 7:00 до 23:00.";


function openState(){
  var p;
  try{ p = new Intl.DateTimeFormat("en-GB",{timeZone:"Asia/Bishkek",hour:"2-digit",minute:"2-digit",hour12:false}).format(new Date()).split(":"); }
  catch(e){ var n=new Date(); p=[n.getHours(),n.getMinutes()]; }
  var m = (+p[0])*60 + (+p[1]), open = m >= 7*60 && m < 23*60;
  document.querySelectorAll("[data-open]").forEach(function(el){
    el.textContent = open ? "Открыто до 23:00" : "Закрыто · откроется в 7:00";
    el.classList.toggle("closed", !open);
  });
}
openState(); setInterval(openState, 60000);

var burger = document.getElementById("burger"), nav = document.getElementById("nav");
function setNav(o){ nav.classList.toggle("open",o); burger.setAttribute("aria-expanded",String(o)); }
if (burger){
  burger.addEventListener("click", function(){ setNav(!nav.classList.contains("open")); });
  nav.querySelectorAll("a").forEach(function(a){ a.addEventListener("click", function(){ setNav(false); }); });
  document.addEventListener("keydown", function(e){ if (e.key==="Escape") setNav(false); });
}

var hdr = document.getElementById("hdr"), lastY = scrollY, ticking = false;
function onScroll(){
  var y = scrollY;
  if (hdr){
    hdr.classList.toggle("scrolled", y > 40);
    var menuOpen = nav && nav.classList.contains("open");
    if (y > lastY + 4 && y > 140 && !menuOpen) hdr.classList.add("hide");
    else if (y < lastY - 4 || y <= 140) hdr.classList.remove("hide");
  }
  lastY = y; ticking = false;
}
addEventListener("scroll", function(){ if (!ticking){ ticking = true; requestAnimationFrame(onScroll); } }, {passive:true});
onScroll();

document.querySelectorAll(".tab").forEach(function(t){
  t.addEventListener("click", function(){
    var f = t.getAttribute("data-f");
    document.querySelectorAll(".tab").forEach(function(x){ x.setAttribute("aria-selected", String(x===t)); });
    document.querySelectorAll("#sched .sc").forEach(function(c){ c.hidden = !(f==="all" || c.getAttribute("data-g")===f); });
  });
});

var form = document.getElementById("form");
if (form) form.addEventListener("submit", function(e){
  e.preventDefault();
  var g = function(n){ var el = form.elements[n]; return el ? el.value.trim() : ""; };
  var lines = ["Здравствуйте! Хочу записаться на пробное занятие.", "Имя: " + g("name"), "Направление: " + g("svc")];
  if (g("when")) lines.push("Когда удобно: " + g("when"));
  if (g("who")) lines.push("Для кого: " + g("who"));
  if (g("msg")) lines.push("Комментарий: " + g("msg"));
  window.open("https://wa.me/" + PHONE + "?text=" + encodeURIComponent(lines.join("\n")), "_blank", "noopener");
});

document.querySelectorAll("[data-year]").forEach(function(e){ e.textContent = new Date().getFullYear(); });

var els = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window && !reduce){
  var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add("in"); io.unobserve(e.target); } }); }, {rootMargin:"0px 0px -6% 0px"});
  els.forEach(function(e){ io.observe(e); });
} else els.forEach(function(e){ e.classList.add("in"); });
})();
