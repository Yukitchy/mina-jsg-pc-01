// 症状・フレーズ・目安・連絡先。薬の名前/成分/値段/画像は meds.js（tools/meds.json から tools/meds.py で生成）
window.HELP = {
  disclaimer: "General information only, not medical advice. The medicines listed are common examples sold in Japan. Always ask the pharmacist, especially if you are pregnant, buying for a child, have allergies or take other medicines.",
  symptoms: [
    { id: "throat", en: "Sore throat", ja: "喉の痛み", say: { ja: "喉が痛いです。", ro: "Nodo ga itai desu." },
      meds: [
        { id: "perak", what: "Tablet for a swollen, painful throat" },
        { id: "ryukakusan", what: "Herbal granules for cough and throat, no water needed" },
        { id: "nodonuru", what: "Throat spray that disinfects" } ],
      see: "Pain so bad you can't swallow water, or it lasts more than 4–5 days." },
    { id: "fever", en: "Fever", ja: "熱", say: { ja: "熱があります。", ro: "Netsu ga arimasu." },
      meds: [
        { id: "tylenol", what: "Fever and pain relief, gentle on the stomach" },
        { id: "bufferin", what: "Fever and pain relief" },
        { id: "evea", what: "Fever and pain relief" } ],
      see: "38°C or higher for more than 3 days, or with a stiff neck or rash." },
    { id: "cough", en: "Cough", ja: "咳", say: { ja: "咳が出ます。", ro: "Seki ga demasu." },
      meds: [
        { id: "contac", what: "Long-lasting cough capsule" },
        { id: "bron", what: "Cough syrup" } ],
      see: "Cough with shortness of breath, or lasting more than 2 weeks." },
    { id: "nose", en: "Runny nose", ja: "鼻水", say: { ja: "鼻水が出ます。", ro: "Hanamizu ga demasu." },
      meds: [
        { id: "pabronbien", what: "Runny nose and sneezing" },
        { id: "allegra", what: "Runny or blocked nose from hay fever, less drowsy" } ],
      see: "Thick yellow mucus with face pain for more than 10 days." },
    { id: "head", en: "Headache", ja: "頭痛", say: { ja: "頭が痛いです。", ro: "Atama ga itai desu." },
      meds: [
        { id: "tylenol", what: "Pain relief, gentle on the stomach" },
        { id: "evequick", what: "Fast headache relief" } ],
      see: "Sudden, the worst headache of your life — call 119." },
    { id: "stomach", en: "Stomach ache", ja: "腹痛", say: { ja: "お腹が痛いです。", ro: "Onaka ga itai desu." },
      meds: [
        { id: "buscopan", what: "Cramping stomach pain" },
        { id: "ohta", what: "Heavy stomach, indigestion" } ],
      see: "Sharp pain in the lower right, or pain that keeps getting worse." },
    { id: "diarrhea", en: "Diarrhea", ja: "下痢", say: { ja: "下痢をしています。", ro: "Geri o shite imasu." },
      meds: [
        { id: "stoppa", what: "Stops diarrhea, no water needed" },
        { id: "seirogan", what: "Classic Japanese diarrhea pill (strong smell)" },
        { id: "biofermin", what: "Probiotic to settle your gut" } ],
      see: "Blood in the stool, high fever, or you can't keep water down." },
    { id: "cold", en: "General cold", ja: "風邪", say: { ja: "風邪をひきました。", ro: "Kaze o hikimashita." },
      meds: [
        { id: "pabrongold", what: "All-in-one cold medicine" },
        { id: "kakkonto", what: "Herbal (Kampo) for the first chills" } ],
      see: "Not better after 3–4 days, or getting worse." }
  ],
  ask: { ja: "この症状に合う薬は\u200Bありますか？", ro: "Kono shōjō ni au kusuri wa arimasu ka?", en: "Do you have medicine for these symptoms?" },
  phrases: [
    { en: "Do you have medicine for this?", ja: "この症状に合う薬は\u200Bありますか？", ro: "Kono shōjō ni au kusuri wa arimasu ka?" },
    { en: "I'd like one that won't make me sleepy.", ja: "眠くならない薬がいいです。", ro: "Nemuku naranai kusuri ga ii desu." },
    { en: "It's for a child.", ja: "子ども用です。", ro: "Kodomo-yō desu." },
    { en: "I have an allergy.", ja: "アレルギーがあります。", ro: "Arerugī ga arimasu." },
    { en: "I'm pregnant.", ja: "妊娠しています。", ro: "Ninshin shite imasu." },
    { en: "How many times a day should I take it?", ja: "1日に何回飲みますか？", ro: "Ichinichi ni nankai nomimasu ka?" },
    { en: "Is there a clinic nearby that speaks English?", ja: "近くに英語が通じる病院はありますか？", ro: "Chikaku ni eigo ga tsūjiru byōin wa arimasu ka?" },
    { en: "Please call an ambulance.", ja: "救急車を呼んでください。", ro: "Kyūkyūsha o yonde kudasai." }
  ],
  wait: [ "You can eat, drink and sleep", "Mild fever that goes down with medicine", "Feeling a little better each day" ],
  clinic: [ "Fever of 38°C or more for over 3 days", "Not better after 3–4 days of medicine", "Can't keep food or water down", "Blood in stool, vomit or phlegm" ],
  sos: [ "Hard to breathe or chest pain", "Fainting, confusion or a seizure", "Sudden, severe headache", "Face drooping or can't speak clearly" ],
  contacts: [
    { n: "119", tel: "119", en: "Ambulance & fire", sub: "Free · 24h · say “Kyūkyū desu” (emergency)", sos: true },
    { n: "#7119", tel: "#7119", en: "Not sure if you need an ambulance?", sub: "Medical advice · Japanese · where available, hours vary by region" },
    { n: "050-3816-2787", tel: "05038162787", en: "Japan Visitor Hotline", sub: "JNTO · English · 24h · finds hospitals" }
  ]
};
