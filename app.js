(function () {
  const CONFIG = window.BP_CONFIG;
  const DATA = window.BP_DATA;
  const I18N = window.BP_I18N;
  const app = document.getElementById("app");
  const LANGS = ["fr", "it", "en"];

  function parseHash() {
    const raw = (location.hash || "#/fr").replace(/^#\/?/, "");
    const parts = raw.split("/").filter(Boolean);
    let lang = LANGS.includes(parts[0]) ? parts[0] : null;
    if (!lang) {
      const nav = (navigator.language || "fr").slice(0, 2);
      lang = LANGS.includes(nav) ? nav : "fr";
    }
    const page = parts[1] || "home";
    const id = parts[2] || "";
    return { lang, page, id };
  }

  function go(lang, page, id) {
    const path = id ? `#/${lang}/${page}/${id}` : page === "home" ? `#/${lang}` : `#/${lang}/${page}`;
    location.hash = path;
  }

  function t(lang) { return I18N[lang] || I18N.fr; }

  function compass() {
    return `<svg class="compass-svg" viewBox="0 0 200 200" aria-hidden="true">
      <circle cx="100" cy="100" r="78" fill="none" stroke="#e6d7b8" stroke-width="1"/>
      <circle cx="100" cy="100" r="54" fill="none" stroke="#c4a36a" stroke-width="0.6"/>
      <g class="needle">
        <polygon points="100,28 108,100 100,92 92,100" fill="#f3eee4"/>
        <polygon points="100,172 108,100 100,108 92,100" fill="#b5683a"/>
      </g>
      <circle cx="100" cy="100" r="6" fill="#f3eee4"/>
    </svg>`;
  }

  function header(lang, page) {
    const i = t(lang);
    const link = (p, label, extra) =>
      `<a href="#/${lang}${p === "home" ? "" : "/" + p}" class="${page === p ? "active" : ""} ${extra || ""}">${label}</a>`;
    return `<header class="site-header"><div class="wrap header-inner">
      <a class="brand" href="#/${lang}">
        <svg class="brand-mark" viewBox="0 0 34 34" aria-hidden="true">
          <circle cx="17" cy="17" r="15.5" fill="none" stroke="#2c4a3e" stroke-width="1.4"/>
          <path d="M17 5 L19.2 17 L17 15.2 L14.8 17 Z" fill="#2c4a3e"/>
          <path d="M17 29 L19.2 17 L17 18.8 L14.8 17 Z" fill="#b5683a"/>
        </svg>
        <span><span class="brand-name">${CONFIG.brand}</span><span class="brand-sub">${i.brandSub}</span></span>
      </a>
      <button class="menu-btn" id="menuBtn" aria-expanded="false">Menu</button>
      <nav class="nav" id="nav">
        ${link("home", i.nav.home)}
        ${link("formations", i.nav.formations)}
        ${link("tarifs", i.nav.tarifs)}
        ${link("calendrier", i.nav.calendrier)}
        ${link("retraite", i.nav.retraite)}
        ${link("methode", i.nav.methode)}
        ${link("inscription", i.nav.inscription, "nav-cta")}
        <div class="langs">${LANGS.map(l =>
          `<button data-lang="${l}" aria-current="${l === lang ? "true" : "false"}">${l.toUpperCase()}</button>`
        ).join("")}</div>
      </nav>
    </div></header>`;
  }

  function footer(lang) {
    const i = t(lang);
    return `<footer class="footer"><div class="wrap footer-inner">
      <span>${i.footerNote}</span>
      <span><a href="#/${lang}/mentions">${i.nav.mentions}</a> ·
      <a href="${CONFIG.questionnaireUrl}" target="_blank" rel="noopener">${i.ctaQuiz}</a></span>
    </div></footer>`;
  }

  function euro(n) {
    return new Intl.NumberFormat("fr-FR", { style: "currency", currency: "EUR", maximumFractionDigits: 0 }).format(n);
  }

  function home(lang) {
    const i = t(lang);
    return `<section class="hero"><div class="wrap hero-grid">
      <div>
        <p class="kicker">${i.kicker}</p>
        <h1>${i.heroTitle}</h1>
        <p class="lede">${i.lede}</p>
        <div class="actions">
          <a class="btn btn-primary" href="#/${lang}/formations">${i.ctaCatalog}</a>
          <a class="btn btn-ghost" href="#/${lang}/calendrier">${i.ctaWebinar}</a>
          <a class="btn btn-ghost" href="${CONFIG.questionnaireUrl}" target="_blank" rel="noopener">${i.ctaQuiz}</a>
        </div>
      </div>
      <div class="compass-card">
        <span class="pole n">${i.poles.n}</span>
        <span class="pole e">${i.poles.e}</span>
        <span class="pole s">${i.poles.s}</span>
        <span class="pole w">${i.poles.w}</span>
        ${compass()}
      </div>
    </div>
    <div class="wrap stats">${i.stats.map(s => `<div class="stat"><b>${s.n}</b><span>${s.l}</span></div>`).join("")}</div>
    </section>
    <section><div class="wrap">
      <div class="section-head"><h2>${i.homePolesTitle}</h2><p>${i.homePolesLead}</p></div>
      <div class="cards">${DATA.poles.map(p => {
        const first = p.formations[0];
        return `<a class="card" href="#/${lang}/formations/${first}">
          <p class="meta">${i.poleNames[p.id]}</p>
          <h3>${i.titles[first]}</h3>
          <p>${i.poleLeads[p.id]}</p>
        </a>`;
      }).join("")}</div>
    </div></section>
    <section><div class="wrap split">
      <div>
        <p class="kicker">${i.nav.methode}</p>
        <h2>${i.methodTitle}</h2>
        <p class="muted">${i.methodLead}</p>
        ${i.methodPoints.map(p => `<div class="day" style="margin-top:12px"><h4>${p.t}</h4><p class="muted">${p.d}</p></div>`).join("")}
      </div>
      <div class="panel">
        <p class="kicker">${CONFIG.trainerRole[lang]}</p>
        <h2>${i.aboutTitle}</h2>
        <p>${i.aboutBody}</p>
        <p><a class="btn btn-forest" href="#/${lang}/inscription">${i.nav.inscription}</a></p>
      </div>
    </div></section>
    <section><div class="wrap panel">
      <h2>${i.homeCtaTitle}</h2>
      <p class="muted">${i.homeCtaLead}</p>
      <p><a class="btn btn-primary" href="#/${lang}/calendrier">${i.ctaWebinar}</a></p>
    </div></section>`;
  }

  function catalogue(lang) {
    const i = t(lang);
    return `<div class="wrap page-title"><p class="kicker">${i.nav.formations}</p><h1>${i.formationsTitle}</h1><p class="lede">${i.formationsLead}</p></div>
    <section style="padding-top:0"><div class="wrap cards">
      ${DATA.formations.map(f => `<a class="card" href="#/${lang}/formations/${f.id}">
        <p class="meta">${i.poleNames[f.pole]} · ${typeof f.days === "number" ? f.days + " " + (f.days > 1 ? i.days : i.day) : f.days + " " + i.days}</p>
        <h3>${i.titles[f.id]}</h3>
        <p>${i.objectivesText[f.id]}</p>
      </a>`).join("")}
    </div></section>`;
  }

  function formation(lang, id) {
    const i = t(lang);
    const f = DATA.formations.find(x => x.id === id);
    if (!f) return catalogue(lang);
    const prog = i.programs[id] || [];
    return `<div class="wrap page-title">
      <p class="breadcrumb"><a href="#/${lang}/formations">${i.back}</a></p>
      <p class="kicker">${i.poleNames[f.pole]}</p>
      <h1>${i.titles[id]}</h1>
      <p class="lede">${i.objectivesText[id]}</p>
      <div class="actions">
        <a class="btn btn-primary" href="#/${lang}/inscription">${i.registerThis}</a>
        <a class="btn btn-ghost" href="#/${lang}/tarifs">${i.nav.tarifs}</a>
      </div>
    </div>
    <section style="padding-top:12px"><div class="wrap split">
      <div class="program">
        <h3>${i.program}</h3>
        ${prog.map(d => `<div class="day"><h4>${d.t}</h4><ul>${d.items.map(x => `<li>${x}</li>`).join("")}</ul></div>`).join("")}
      </div>
      <div>
        <div class="panel">
          <p class="meta">${i.duration}</p>
          <p><strong>${typeof f.days === "number" ? f.days + " " + (f.days > 1 ? i.days : i.day) : f.days + " " + i.days}</strong></p>
          <p class="meta" style="margin-top:16px">${i.audience}</p>
          <p class="muted">${i.audiences[id]}</p>
          <p class="meta" style="margin-top:16px">${i.deliverables}</p>
          <p class="muted">${i.deliverableText[id]}</p>
        </div>
      </div>
    </div></section>`;
  }

  function tarifs(lang) {
    const i = t(lang);
    const p = DATA.prices;
    const rows = [
      [i.offers.online2, p.online.d2[1], p.online.d2[2], p.online.d2[3]],
      [i.offers.online1, p.online.d1[1], p.online.d1[2], p.online.d1[3]],
      [i.offers.cycle, p.online.cycle[1], p.online.cycle[2], p.online.cycle[3]],
      [i.offers.intra, p.online.intraDay[1], p.online.intraDay[2], p.online.intraDay[3]],
      [i.offers.half, p.online.intraHalf[1], p.online.intraHalf[2], p.online.intraHalf[3]],
      [i.offers.pres2, p.presentielIT.d2, "—", "—"],
      [i.offers.presIntra, p.presentielIT.intraDay, "—", "—"],
      [i.offers.retreat, p.retreat[1], p.retreat[2], p.retreat[3] + "*"]
    ];
    return `<div class="wrap page-title"><p class="kicker">${i.nav.tarifs}</p><h1>${i.tarifsTitle}</h1><p class="lede">${i.tarifsLead}</p></div>
    <section style="padding-top:0"><div class="wrap">
      <div class="panel" style="margin-bottom:22px">
        <h3>${i.calcTitle}</h3>
        <div class="calc">
          <label>${i.calcOffer}<select id="calcOffer">
            <option value="online.d2">online 2j</option>
            <option value="online.d1">online 1j</option>
            <option value="online.cycle">cycle</option>
            <option value="online.intraDay">intra 1j</option>
            <option value="online.intraHalf">demi-journée</option>
            <option value="retreat">retraite</option>
          </select></label>
          <label>${i.calcZone}<select id="calcZone">
            <option value="1">1</option><option value="2">2</option><option value="3">3</option>
          </select></label>
          <div><span class="tiny">${i.calcResult}</span><p class="price" id="calcOut">${euro(p.online.d2[1])}</p></div>
        </div>
      </div>
      <table>
        <thead><tr><th>${i.zone}</th><th>${i.coef}</th><th>${i.countries}</th></tr></thead>
        <tbody>${[1,2,3].map(z => `<tr><td>${z}</td><td>${p.zone[z].coef}</td><td>${p.zone[z]["countries_" + lang]}</td></tr>`).join("")}</tbody>
      </table>
      <table style="margin-top:24px">
        <thead><tr><th>${i.offer}</th><th>Z1</th><th>Z2</th><th>Z3</th></tr></thead>
        <tbody>${rows.map(r => `<tr><td>${r[0]}</td><td class="price">${typeof r[1]==="number"?euro(r[1]):r[1]}</td><td class="price">${typeof r[2]==="number"?euro(r[2]):r[2]}</td><td class="price">${typeof r[3]==="number"?euro(r[3]):r[3]}</td></tr>`).join("")}</tbody>
      </table>
      <p class="tiny">* ${lang==="fr"?"2 bourses maximum":lang==="it"?"massimo 2 borse":"maximum 2 scholarships"}</p>
      <div class="split" style="margin-top:28px">
        <div class="panel"><h3>${i.discountsTitle}</h3><ul>${i.discounts.map(d=>`<li>${d}</li>`).join("")}</ul></div>
        <div class="panel"><h3>${i.rulesTitle}</h3><ul>${i.rules.map(d=>`<li>${d}</li>`).join("")}</ul></div>
      </div>
    </div></section>`;
  }

  function fmtDate(iso, lang) {
    if (!iso) return "";
    const d = new Date(iso + "T12:00:00");
    return d.toLocaleDateString(lang === "en" ? "en-GB" : lang, { weekday: "short", day: "numeric", month: "long" });
  }

  function calendrier(lang) {
    const i = t(lang);
    return `<div class="wrap page-title"><p class="kicker">${i.nav.calendrier}</p><h1>${i.calendarTitle}</h1><p class="lede">${i.calendarLead}</p></div>
    <section style="padding-top:0"><div class="wrap">
      ${DATA.webinars.map(w => {
        if (!w.dates) return `<div class="webinar"><div class="when">08 / 2027</div><div><h3>${i.webinarTitles[w.id]}</h3><p class="muted">${i.pause}</p></div></div>`;
        return `<div class="webinar">
          <div class="when">${String(w.month).padStart(2,"0")} / 2027</div>
          <div>
            <h3 style="margin:0 0 6px">${i.webinarTitles[w.id]}</h3>
            <p class="muted">FR ${fmtDate(w.dates.fr,"fr")} · IT ${fmtDate(w.dates.it,"it")} · EN ${fmtDate(w.dates.en,"en")} · 18:00 CET</p>
            <div class="lang-pills">
              <span class="pill">FR · ${i.webinarChannels.fr}</span>
              <span class="pill">IT · ${i.webinarChannels.it}</span>
              <span class="pill">EN · ${i.webinarChannels.en}</span>
            </div>
          </div>
        </div>`;
      }).join("")}
      <p style="margin-top:22px"><a class="btn btn-primary" href="#/${lang}/inscription">${i.ctaWebinar}</a></p>
    </div></section>`;
  }

  function retraite(lang) {
    const i = t(lang);
    return `<div class="wrap page-title"><p class="kicker">${i.retreatKicker}</p><h1>${i.retreatTitle}</h1><p class="lede">${i.retreatLead}</p></div>
    <section style="padding-top:0"><div class="wrap split">
      <div class="program">${i.retreatDays.map(d => `<div class="day"><h4>${d.t}</h4><p class="muted">${d.d}</p></div>`).join("")}</div>
      <div class="panel">
        <p>${i.retreatEthics}</p>
        <p class="price" style="margin-top:16px">${euro(750)} <span class="tiny">${i.perPerson}</span></p>
        <p class="tiny">Zone 3: ${euro(400)} (max 2)</p>
        <p><a class="btn btn-primary" href="#/${lang}/inscription">${i.registerThis}</a></p>
      </div>
    </div></section>`;
  }

  function methode(lang) {
    const i = t(lang);
    return `<div class="wrap page-title"><h1>${i.methodeTitle}</h1><p class="lede">${i.methodeLead}</p></div>
    <section style="padding-top:0"><div class="wrap cards">
      ${i.pedagogy.map(p => `<div class="card"><h3>${p.t}</h3><p>${p.d}</p></div>`).join("")}
    </div>
    <div class="panel" style="margin-top:22px">
      <h3>${i.customTitle}</h3>
      <ul>${i.custom.map(c => `<li>${c}</li>`).join("")}</ul>
    </div>
    <div class="panel" style="margin-top:16px">
      <h3>${i.aboutTitle}</h3>
      <p>${i.aboutBody}</p>
    </div>
    </section>`;
  }

  function formMessage(fd) {
    return [
      `Boussole de paix — demande`,
      `Langue: ${fd.lang}`,
      `Nom: ${fd.name}`,
      `Email: ${fd.email}`,
      `Organisation: ${fd.org}`,
      `Pays: ${fd.country}`,
      `Profil: ${fd.type}`,
      `Intérêt: ${fd.interest}`,
      ``,
      fd.message
    ].join("\n");
  }

  function inscription(lang) {
    const i = t(lang);
    return `<div class="wrap page-title"><h1>${i.formTitle}</h1><p class="lede">${i.formLead}</p></div>
    <section style="padding-top:0"><div class="wrap split">
      <form id="regForm" class="panel">
        <div class="form-row">
          <label>${i.fields.lang}<select name="lang">${LANGS.map(l => `<option value="${l}" ${l===lang?"selected":""}>${l.toUpperCase()}</option>`).join("")}</select></label>
          <label>${i.fields.interest}<select name="interest">${Object.entries(i.interests).map(([k,v])=>`<option value="${k}">${v}</option>`).join("")}</select></label>
        </div>
        <div class="form-row">
          <label>${i.fields.name}<input name="name" required></label>
          <label>${i.fields.email}<input name="email" type="email" required></label>
        </div>
        <div class="form-row">
          <label>${i.fields.org}<input name="org"></label>
          <label>${i.fields.country}<input name="country" required></label>
        </div>
        <label>${i.fields.type}<select name="type">${Object.entries(i.types).map(([k,v])=>`<option value="${k}">${v}</option>`).join("")}</select></label>
        <label>${i.fields.message}<textarea name="message"></textarea></label>
        <label class="consent"><input type="checkbox" name="consent"> ${i.fields.consent}</label>
        <div class="actions">
          <button class="btn btn-primary" type="submit">${i.send}</button>
          <button class="btn btn-ghost" type="button" id="copyBtn">${i.copy}</button>
        </div>
        <p class="error" id="formErr" hidden></p>
        <p class="notice" id="formOk" hidden></p>
      </form>
      <div>
        <div class="panel">
          <h3>${i.homeCtaTitle}</h3>
          <p class="muted">${i.homeCtaLead}</p>
        </div>
      </div>
    </div></section>`;
  }

  function mentions(lang) {
    const i = t(lang);
    return `<div class="wrap page-title"><h1>${i.mentionsTitle}</h1></div>
    <section style="padding-top:0"><div class="wrap panel">${i.mentionsBody.map(p => `<p>${p}</p>`).join("")}</div></section>`;
  }

  function bind(lang) {
    const nav = document.getElementById("nav");
    const btn = document.getElementById("menuBtn");
    if (btn && nav) btn.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".langs button").forEach(b => {
      b.addEventListener("click", () => {
        const { page, id } = parseHash();
        go(b.dataset.lang, page, id);
      });
    });
    const offer = document.getElementById("calcOffer");
    const zone = document.getElementById("calcZone");
    const out = document.getElementById("calcOut");
    function calc() {
      if (!offer || !zone || !out) return;
      const [group, key] = offer.value.split(".");
      let val;
      if (offer.value === "retreat") val = DATA.prices.retreat[zone.value];
      else val = DATA.prices[group][key][zone.value];
      out.textContent = euro(val);
    }
    if (offer) { offer.addEventListener("change", calc); zone.addEventListener("change", calc); }
    const form = document.getElementById("regForm");
    if (form) {
      const i = t(lang);
      const collect = () => Object.fromEntries(new FormData(form).entries());
      form.addEventListener("submit", (e) => {
        e.preventDefault();
        const err = document.getElementById("formErr");
        const ok = document.getElementById("formOk");
        err.hidden = true; ok.hidden = true;
        const fd = collect();
        if (!fd.consent) { err.hidden = false; err.textContent = i.needConsent; return; }
        const body = formMessage(fd);
        if (CONFIG.contactEmail) {
          const subject = encodeURIComponent("Boussole de paix — " + fd.interest);
          location.href = `mailto:${CONFIG.contactEmail}?subject=${subject}&body=${encodeURIComponent(body)}`;
        }
        ok.hidden = false; ok.textContent = i.sent;
      });
      document.getElementById("copyBtn").addEventListener("click", async () => {
        const fd = collect();
        await navigator.clipboard.writeText(formMessage(fd));
        const ok = document.getElementById("formOk");
        ok.hidden = false; ok.textContent = i.copied;
      });
    }
  }

  function render() {
    const { lang, page, id } = parseHash();
    const i = t(lang);
    document.documentElement.lang = i.htmlLang;
    let body = "";
    if (page === "formations" && id) body = formation(lang, id);
    else if (page === "formations") body = catalogue(lang);
    else if (page === "tarifs") body = tarifs(lang);
    else if (page === "calendrier") body = calendrier(lang);
    else if (page === "retraite") body = retraite(lang);
    else if (page === "methode") body = methode(lang);
    else if (page === "inscription") body = inscription(lang);
    else if (page === "mentions") body = mentions(lang);
    else body = home(lang);
    app.innerHTML = header(lang, page === "formations" && id ? "formations" : page) + body + footer(lang);
    bind(lang);
  }

  window.addEventListener("hashchange", render);
  if (!location.hash) {
    const nav = (navigator.language || "fr").slice(0, 2);
    location.hash = `#/${LANGS.includes(nav) ? nav : "fr"}`;
  } else render();
})();
