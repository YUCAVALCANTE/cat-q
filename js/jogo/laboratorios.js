// Cat.q: as contas das bancadas dos mundos 05 a 12. Cada laboratório recebe a configuração escolhida e devolve as medidas.
// São contas fechadas (sem sorteio): a mesma configuração dá sempre o mesmo número. ferramentas/conferir_bancadas.mjs confere tudo no CI.
import { L } from './i18n.js';

const casas = (x, k) => x.toFixed(k).replace('.', L(',', '.'));
export const pct = x => { const v = x * 100; return `${v > 0 && v < .01 ? L('menos de 0,01', 'under 0.01') : casas(v, v === 0 || v >= 99.95 ? 0 : v < .1 ? 2 : v < 10 || v > 99 ? 1 : 0)}%`; };
const inteiro = x => Math.round(x).toLocaleString(L('pt-BR', 'en-GB'));
const anos = x => { const n = Math.abs(x); return `${x > 0 ? '+' : x < 0 ? '−' : ''}${n} ${L(n === 1 ? 'ano' : 'anos', n === 1 ? 'year' : 'years')}`; };
const UN = [['B', 'B'], ['KB', 'KB'], ['MB', 'MB'], ['GB', 'GB'], ['TB', 'TB'], ['PB', 'PB'], ['EB', 'EB']];
export function bytes(b) { let i = 0; while (b >= 1024 && i < 6) { b /= 1024; i++; } return b >= 1e6 ? `${b.toExponential(0).replace('e+', ' × 10^')} EB` : `${casas(b, b < 10 && b % 1 ? 1 : 0)} ${UN[i][0]}`; }

export const mdc = (a, b) => { while (b) [a, b] = [b, a % b]; return a; };
export function potenciaMod(a, x, N) { let r = 1n, b = BigInt(a) % BigInt(N); const n = BigInt(N); for (let e = BigInt(x); e > 0n; e >>= 1n) { if (e & 1n) r = r * b % n; b = b * b % n; } return Number(r); }
export function periodo(a, N) { let x = a % N, r = 1; while (x !== 1) { x = x * a % N; if (++r > N) return 0; } return r; }

// nome, formato e, para o desenho, a escala da barra (1 = a barra inteira)
const direto = x => x;
export const MEDIDAS = {
  certo: [() => L('Resposta certa', 'Right answer'), pct, direto], profundidade: [() => L('Portas em sequência', 'Gates in a row'), inteiro],
  erroLogico: [() => L('Erro depois do voto', 'Error after the vote'), pct, direto], qubits: [() => L('Qubits gastos', 'Qubits used'), inteiro],
  numeros: [() => L('Amplitudes guardadas', 'Amplitudes stored'), x => (x < 1e9 ? inteiro(x) : `2^${Math.log2(x)}`)], memoria: [() => L('Memória', 'Memory'), bytes, x => Math.log2(x) / 70],
  acha: [() => L('Chance de achar', 'Chance of finding it'), pct, direto], classico: [() => L('Chute com as mesmas perguntas', 'Guessing with the same questions'), pct, direto], perguntas: [() => L('Perguntas', 'Questions'), inteiro],
  periodo: [() => L('Período', 'Period'), inteiro], fator: [() => L('O que o máximo divisor entrega', 'What the common divisor gives'), x => x],
  folga: [() => L('Folga', 'Slack'), anos, x => Math.max(0, Math.min(1, (x + 30) / 60))], fim: [() => L('Tempo pedido (X + Y)', 'Time needed (X + Y)'), x => `${x} ${L('anos', 'years')}`],
  sobram: [() => L('Bits que sobram', 'Bits left'), inteiro], erros: [() => L('Erro nos bits guardados', 'Error in the kept bits'), pct, direto], escapa: [() => L('Chance de a espiã passar', 'Chance the spy gets through'), pct, direto],
  balanco: [() => L('Balanço típico', 'Typical wobble'), x => `± ${casas(x * 100, x < .01 ? 2 : 1)}%`, x => x * 2], medidas: [() => L('Medidas', 'Measurements'), inteiro],
};

const comb = (n, k) => { let c = 1; for (let i = 0; i < k; i++) c = c * (n - i) / (i + 1); return c; };
const LABS = {
  // H aplicada várias vezes seguidas (número par: a resposta ideal é sempre 0). Depois de cada porta, com chance p, um erro X, Y ou Z: dois dos três invertem a resposta (o mesmo modelo da bancada de circuitos).
  ruido: ({ d, p, e = 0 }) => { const sinal = (1 - 4 * p / 3) ** d, c = .5 + sinal / 2; return { certo: c * (1 - e) + (1 - c) * e, profundidade: d }; },
  // código de repetição: d qubits, voto da maioria, só erros de inversão e verificação perfeita
  repeticao: ({ d, p }) => { let f = 0; for (let k = (d + 1) / 2; k <= d; k++) f += comb(d, k) * p ** k * (1 - p) ** (d - k); return { erroLogico: f, qubits: 2 * d - 1 }; },
  memoria: ({ n }) => ({ numeros: 2 ** n, memoria: 16 * 2 ** n }),
  // busca de Grover com um só item marcado
  grover: ({ N, k }) => ({ acha: Math.sin((2 * k + 1) * Math.asin(1 / Math.sqrt(N))) ** 2, classico: Math.min(1, k / N), perguntas: k }),
  periodo({ N, a }) {
    const g = mdc(a, N); if (g > 1) return { periodo: 0, fator: L(`${g}: ${a} já divide junto com ${N}`, `${g}: ${a} already shares it with ${N}`), util: 1 };
    const r = periodo(a, N); if (r % 2) return { periodo: r, fator: L('nada: período ímpar', 'nothing: odd period'), util: 0 };
    const m = potenciaMod(a, r / 2, N), f = [mdc(m - 1, N), mdc(m + 1, N)], bom = f.some(x => x > 1 && x < N);
    return { periodo: r, fator: bom ? `${f[0]} × ${f[1]}` : L('nada: só 1 e o próprio número', 'nothing: just 1 and the number itself'), util: bom ? 1 : 0 };
  },
  mosca: ({ x, y, z }) => ({ fim: x + y, folga: z - x - y }),
  // BB84: metade das bases combina; uma espiã que intercepta tudo e mede em base sorteada erra 25% dos bits guardados
  bb84: ({ n, f, t }) => ({ sobram: n / 2 - t, erros: f / 4, escapa: (1 - f / 4) ** t }),
  amostra: ({ N }) => ({ balanco: .5 / Math.sqrt(N), medidas: N }),
};
export const experimento = (lab, p) => LABS[lab](p);
