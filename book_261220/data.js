// 옴니캔버스 고전 번역 서재 — 문장 데이터
// 이북과 '아침 한 문장' 앱이 함께 쓰는 파일입니다.
// 새 문장은 해당 장의 s 배열 끝에 { id, la, ko } 형태로 추가하면 됩니다.
window.LIBRARY = {
  updated: "2026-12-20",
  books: [
    {
      id: "seneca-brevitate",
      title: "세네카의 인생수업",
      original: "De Brevitate Vitae",
      author: "루키우스 안나이우스 세네카",
      authorOriginal: "L. Annaeus Seneca",
      lang: "la",
      translators: "Rio · 노바",
      chapters: [
        {
          ch: "제1장",
          original: "Caput I",
          s: [
            {
              id: "1.1",
              la: "Maior pars mortalium, Pauline, de naturae malignitate conqueritur, quod in exiguum aevi gignimur, quod haec tam velociter, tam rapide dati nobis temporis spatia decurrant, adeo ut exceptis admodum paucis ceteros in ipso vitae apparatu vita destituat.",
              ko: "파울리누스 님, 사람들은 대부분 자연이 너무 박하다고 불평합니다. 인생은 짧게 주어졌는데, 그 짧은 시간마저 눈 깜짝할 새에 지나가 버린다고요. 그래서 아주 드문 몇 사람을 빼면, 다들 이제 좀 살아 보려는 참에 인생이 끝나 버린다는 겁니다."
            },
            {
              id: "1.2",
              la: "Nec huic publico, ut opinantur, malo turba tantum et inprudens vulgus ingemuit; clarorum quoque virorum hic affectus querellas evocavit. Inde illa maximi medicorum exclamatio est: \"vitam brevem esse, longam artem.\"",
              ko: "모두가 겪는 이 불행을 두고 한탄하는 건, 흔히들 생각하듯 철없는 보통 사람들만이 아닙니다. 이름난 사람들도 같은 심정으로 탄식해 왔지요. 가장 위대한 의사가 \"인생은 짧고, 배움의 길은 길다\"고 외친 것도 그래서입니다."
            }
          ]
        }
      ]
    }
  ]
};
