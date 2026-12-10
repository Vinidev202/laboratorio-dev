import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
const html = readFileSync(new URL('./index.html', import.meta.url), 'utf8');
const context = vm.createContext({});
vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1], context);
const base = {preco:'4200',troca:'1800',entrada:'600',taxa:'0',parcelas:'10'};
const run = changes => context.simular({...base,...changes});
assert.equal(run({}).total,180000);
assert.equal(run({}).parcela,18000);
assert.equal(run({taxa:'10'}).acrescimo,18000);
const fractional = run({preco:'100.01',troca:'0',entrada:'0',parcelas:'3'});
assert.equal(fractional.parcela * 2 + fractional.ultima,10001);
assert.equal(run({preco:'0',troca:'0',entrada:'0'}).total,0);
assert.equal(context.emCentavos('0,29'),29);
for (const changes of [{preco:'-1'},{entrada:'9999'},{taxa:'101'},{parcelas:'0'},{parcelas:'1.5'},{preco:''},{preco:'NaN'},{preco:'1.001'}]) {
  assert.throws(() => run(changes));
}
console.log('Simulador: cálculo, arredondamento, saldo zero e validações passaram.');
