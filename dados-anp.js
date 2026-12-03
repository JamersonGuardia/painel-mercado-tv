/* Mercado brasileiro de lubrificante acabado — ANP, Painel Dinâmico do Mercado Brasileiro de Lubrificantes (fonte SIMP).
   Filtro usado: produto = todos MENOS óleos básicos (Grupo I a V, rerrefinados e "outros óleos lubrificantes básicos").
   Volume em litros. Para atualizar: repetir o filtro no painel da ANP e trocar os números abaixo. */
window.DADOS_ANP = {
  copiadoEm: "03/12/2026",
  periodo: "jan a out/2026",
  periodoAnterior: "2025",
  totalLitros: 1364181000,
  mensal2026: [130, 124, 167, 145, 135, 113, 137, 152, 134, 128],            // mil m³
  mensal2025: [129, 125, 127, 130, 136, 128, 141, 141, 141, 145, 126, 113],  // mil m³
  ranking: [
    { empresa: "ICONIC", litros: 232791441, pos2025: 1 },
    { empresa: "VIBRA", litros: 215569631, pos2025: 2 },
    { empresa: "COSAN LUBRIFICANTES", litros: 149021989, pos2025: 4 },
    { empresa: "BLUEWAY TRADING", litros: 148493040, pos2025: 5 },
    { empresa: "PETRONAS", litros: 136206348, pos2025: 3 },
    { empresa: "USIQUIMICA", litros: 26208780, pos2025: 13 },
    { empresa: "CASTROL", litros: 23395286, pos2025: 8 },
    { empresa: "INGRAX", litros: 23108062, pos2025: 7 },
    { empresa: "PETROBRAS", litros: 22331801, pos2025: 14 },
    { empresa: "QUAKER", litros: 18286703, pos2025: 9 },
    { empresa: "TOTALENERGIES", litros: 18068548, pos2025: null },
    { empresa: "ENERGY PETRO", litros: 17909230, pos2025: 12, nos: true },
    { empresa: "GULF OIL", litros: 17886097, pos2025: 11 },
    { empresa: "KARTER", litros: 17547150, pos2025: 17 },
    { empresa: "MOTUL BRASIL", litros: 14301463, pos2025: 19 },
  ],
  nos2025: { posicao: 12, litros: 19828685, share: 1.25 },
  nosUltimoMes: { mes: "outubro", posicao: 8, litros: 2226791, share: 1.74 },
};
