/* Medição do site Boa Vida Repasses: Microsoft Clarity (projeto "Boa Vida Repasses").
   Origem da visita: ?utm_source=grupo | instagram | whatsapp | status ... (sem utm = "direto").
   Eventos de clique (aparecem no Clarity como "Eventos inteligentes / personalizados"):
   grupo_<local>, whatsapp_<local>, consulta_valor, ver_carros_<local>, instagram_<local>, laudo, abrir_carro. */
(function () {
  var CLARITY_ID = "ztojf3i4fe";
  var pagina = (document.body && document.body.getAttribute("data-pagina")) || "inicio";
  var carro = (document.body && document.body.getAttribute("data-carro")) || "";
  var origem = "";
  try { origem = (new URLSearchParams(location.search).get("utm_source") || "").toLowerCase(); } catch (e) {}
  try { if (origem) sessionStorage.setItem("bvr_origem", origem); else origem = sessionStorage.getItem("bvr_origem") || ""; } catch (e) {}

  (function (c, l, a, r, i, t, y) {
    c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
    t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i;
    y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
  })(window, document, "clarity", "script", CLARITY_ID);
  window.clarity("set", "origem", origem || "direto");
  window.clarity("set", "pagina", pagina);
  if (carro) window.clarity("set", "carro", carro);

  function local(el) {
    if (el.closest("header")) return "topo";
    if (el.closest(".flutuante")) return "flutuante";
    if (el.closest(".barra-home")) return "barra";
    if (el.closest("footer")) return "rodape";
    var s = el.closest("section");
    if (!s) return "outro";
    if (s.classList.contains("hero")) return "abertura";
    if (s.classList.contains("final")) return "final";
    return s.id || "secao";
  }
  function evento(nome) { try { window.clarity("event", nome); } catch (e) {} }

  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest("a");
    if (!a) return;
    var h = a.getAttribute("href") || "";
    var onde = local(a);
    if (h.indexOf("chat.whatsapp.com") > -1) evento("grupo_" + onde);
    else if (h.indexOf("wa.me") > -1) evento(a.closest(".carro-acoes,.barra-carro") ? "consulta_valor" : a.id === "btn-interesse" ? "interesse" : "whatsapp_" + onde);
    else if (h.indexOf("instagram.com") > -1) evento("instagram_" + onde);
    else if (h.indexOf("laudo-cautelar.pdf") > -1) evento("laudo");
    else if (h.indexOf("#estoque") > -1) evento("ver_carros_" + onde);
    else if (h.indexOf("estoque/") > -1) evento("abrir_carro");
  }, true);
  document.addEventListener("play", function (ev) {
    var v = ev.target; if (!v || !v.getAttribute) return;
    var n = v.getAttribute("data-video"); if (n && !v.__contado) { v.__contado = 1; evento("video_" + n); }
  }, true);

  // Aviso de cookies
  var KEY = "bvr_cookies_ok", visto = false;
  try { visto = localStorage.getItem(KEY) === "1"; } catch (e) {}
  if (visto) return;
  var raiz = (pagina === "carro") ? "../../" : "";
  var box = document.createElement("div");
  box.setAttribute("role", "region");
  box.setAttribute("aria-label", "Aviso de cookies");
  var barra = !!document.querySelector(".barra-carro") && window.matchMedia("(max-width:860px)").matches;
  box.style.cssText = "position:fixed;left:0;right:0;bottom:" + (barra ? "calc(72px + env(safe-area-inset-bottom,0px))" : "0") + ";z-index:20;background:rgba(17,35,69,.96);color:#fff;padding:6px max(12px,env(safe-area-inset-left,0px)) " + (barra ? "6px" : "calc(6px + env(safe-area-inset-bottom,0px))") + ";font:12px/1.3 Inter,system-ui,sans-serif;display:flex;gap:10px;align-items:center;justify-content:center";
  var p = document.createElement("p");
  p.style.cssText = "margin:0;flex:1 1 auto";
  p.appendChild(document.createTextNode("Uso cookies para medir as visitas. "));
  var l = document.createElement("a");
  l.href = raiz + "privacidade/"; l.textContent = "Privacidade"; l.style.color = "#fcd34d";
  p.appendChild(l);
  var b = document.createElement("button");
  b.type = "button"; b.textContent = "Ok";
  b.style.cssText = "flex:none;background:#fff;color:#112345;border:0;border-radius:8px;padding:0 16px;font:700 14px Inter,system-ui,sans-serif;cursor:pointer;min-height:34px";
  var flut = document.querySelector(".flutuante");
  if (flut) flut.style.visibility = "hidden";
  b.onclick = function () { try { localStorage.setItem(KEY, "1"); } catch (e) {} box.remove(); document.body.style.paddingBottom = ""; document.documentElement.style.removeProperty("--cookie-h"); if (flut) flut.style.visibility = ""; };
  box.appendChild(p); box.appendChild(b);
  var add = function () { document.body.appendChild(box); document.body.style.paddingBottom = (box.offsetHeight + (barra ? 72 : 0) + (document.querySelector(".barra-home") && window.matchMedia("(max-width:860px)").matches ? 64 : 0)) + "px"; document.documentElement.style.setProperty("--cookie-h", box.offsetHeight + "px"); };
  if (document.body) add(); else document.addEventListener("DOMContentLoaded", add);
})();
