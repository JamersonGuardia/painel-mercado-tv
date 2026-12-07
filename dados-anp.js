/* Mercado brasileiro de lubrificante acabado — ANP, Painel Dinâmico do Mercado Brasileiro de Lubrificantes (fonte SIMP).
   Filtro usado (definido pelo James em 07/12/2026): produto = SÓ estes 9 — CICLO DIESEL, CICLO OTTO, CORRENTE DE MOTOSSERRA,
   ENGRENAGENS E SISTEMAS CIRCULATÓRIOS, HIDRÁULICO, MOTOCICLETAS 4T, MOTORES 2 TEMPOS, MULTIFUNCIONAIS e TRANSMISSÃO AUTOMOTIVA.
   (Fora: óleos básicos, graxas, isolantes, óleo mineral branco, processo, aviação, industriais etc.)
   Volume em litros. Para atualizar: repetir o filtro no painel da ANP e trocar os números abaixo. */
window.DADOS_ANP = {
  copiadoEm: "07/12/2026",
  periodo: "jan a out/2026",
  periodoAnterior: "2025",
  totalLitros: 1076342000,
  mensal2026: [103, 97, 129, 116, 108, 88, 109, 123, 105, 98],               // mil m³
  mensal2025: [100, 98, 102, 101, 109, 101, 114, 111, 114, 116, 102, 92],   // mil m³
  ranking: [
    { empresa: "ICONIC", litros: 199606280, pos2025: 1 },
    { empresa: "VIBRA", litros: 191831807, pos2025: 2 },
    { empresa: "BLUEWAY TRADING", litros: 136560466, pos2025: 5 },
    { empresa: "COSAN LUBRIFICANTES", litros: 135931086, pos2025: 4 },
    { empresa: "PETRONAS", litros: 125355085, pos2025: 3 },
    { empresa: "USIQUIMICA", litros: 25267304, pos2025: 10 },
    { empresa: "CASTROL", litros: 22250909, pos2025: 7 },
    { empresa: "INGRAX", litros: 16968456, pos2025: 9 },
    { empresa: "ENERGY PETRO", litros: 16246023, pos2025: 11, nos: true },
    { empresa: "TOTALENERGIES", litros: 15206991, pos2025: null },
    { empresa: "MOTUL BRASIL", litros: 14286398, pos2025: 13 },
    { empresa: "KARTER", litros: 12046761, pos2025: 15 },
    { empresa: "PROMAX", litros: 9268446, pos2025: 17 },
    { empresa: "LUCHETI", litros: 8735891, pos2025: 14 },
    { empresa: "TECLUB", litros: 8469886, pos2025: 12 },
  ],
  nos2025: { posicao: 11, litros: 17541442, share: 1.39 },
  nosUltimoMes: { mes: "outubro", posicao: 7, litros: 1885445, share: 1.92 },
};
