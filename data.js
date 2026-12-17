window.BP_DATA = {
  poles: [
    { id: "p1", code: "1", formations: ["vente"] },
    { id: "p2", code: "2", formations: ["conflits", "differences", "prejuges"] },
    { id: "p3", code: "3", formations: ["corruption", "dependances"] },
    { id: "p4", code: "4", formations: ["retraite"] }
  ],
  formations: [
    {
      id: "vente",
      pole: "p1",
      days: 2,
      formats: ["inter", "intra", "online"],
      interPriceKey: "d2",
      deliverables: true
    },
    {
      id: "conflits",
      pole: "p2",
      days: 2,
      formats: ["inter", "intra", "online"],
      interPriceKey: "d2",
      deliverables: true
    },
    {
      id: "differences",
      pole: "p2",
      days: 1,
      formats: ["inter", "intra", "online"],
      interPriceKey: "d1",
      deliverables: true
    },
    {
      id: "prejuges",
      pole: "p2",
      days: 1,
      formats: ["inter", "intra", "online"],
      interPriceKey: "d1",
      deliverables: true
    },
    {
      id: "corruption",
      pole: "p3",
      days: "1-2",
      formats: ["inter", "intra", "online"],
      interPriceKey: "d1",
      deliverables: true
    },
    {
      id: "dependances",
      pole: "p3",
      days: "1-2",
      formats: ["inter", "intra", "online"],
      interPriceKey: "d1",
      deliverables: true
    },
    {
      id: "retraite",
      pole: "p4",
      days: 3,
      formats: ["residential"],
      interPriceKey: "retreat",
      deliverables: true
    }
  ],
  prices: {
    zone: {
      1: { coef: 1.0, countries_fr: "Italie, France, Belgique, Luxembourg, Suisse, Allemagne, Canada, Royaume-Uni, Irlande, États-Unis", countries_it: "Italia, Francia, Belgio, Lussemburgo, Svizzera, Germania, Canada, Regno Unito, Irlanda, Stati Uniti", countries_en: "Italy, France, Belgium, Luxembourg, Switzerland, Germany, Canada, United Kingdom, Ireland, United States" },
      2: { coef: 0.7, countries_fr: "Europe du Sud et de l’Est, Maghreb, Liban, Amérique latine", countries_it: "Europa meridionale e orientale, Maghreb, Libano, America Latina", countries_en: "Southern and Eastern Europe, Maghreb, Lebanon, Latin America" },
      3: { coef: 0.4, countries_fr: "Afrique subsaharienne francophone, Haïti, pays à faible revenu", countries_it: "Africa subsahariana francofona, Haiti, paesi a basso reddito", countries_en: "Francophone sub-Saharan Africa, Haiti, low-income countries" }
    },
    online: {
      d2: { 1: 340, 2: 240, 3: 135 },
      d1: { 1: 190, 2: 135, 3: 75 },
      cycle: { 1: 850, 2: 600, 3: 340 },
      intraDay: { 1: 1200, 2: 840, 3: 480 },
      intraHalf: { 1: 700, 2: 490, 3: 280 }
    },
    presentielIT: {
      d2: 450,
      d1: 250,
      intraDay: 1600,
      intraRange: "1500–2000"
    },
    retreat: { 1: 750, 2: 750, 3: 400 },
    associationSub: 2400,
    cyclePresentiel: 1100
  },
  webinars: [
    { id: "w01", month: 1, dates: { fr: "2027-01-12", it: "2027-01-13", en: "2027-01-14" } },
    { id: "w02", month: 2, dates: { fr: "2027-02-09", it: "2027-02-10", en: "2027-02-11" } },
    { id: "w03", month: 3, dates: { fr: "2027-03-09", it: "2027-03-10", en: "2027-03-11" } },
    { id: "w04", month: 4, dates: { fr: "2027-04-13", it: "2027-04-14", en: "2027-04-15" } },
    { id: "w05", month: 5, dates: { fr: "2027-05-11", it: "2027-05-12", en: "2027-05-13" } },
    { id: "w06", month: 6, dates: { fr: "2027-06-08", it: "2027-06-09", en: "2027-06-10" } },
    { id: "w07", month: 7, dates: { fr: "2027-07-13", it: "2027-07-14", en: "2027-07-15" } },
    { id: "w08", month: 8, dates: null },
    { id: "w09", month: 9, dates: { fr: "2027-09-14", it: "2027-09-15", en: "2027-09-16" } },
    { id: "w10", month: 10, dates: { fr: "2027-10-12", it: "2027-10-13", en: "2027-10-14" } },
    { id: "w11", month: 11, dates: { fr: "2027-11-09", it: "2027-11-10", en: "2027-11-11" } },
    { id: "w12", month: 12, dates: { fr: "2027-12-14", it: "2027-12-15", en: "2027-12-16" } }
  ]
};
