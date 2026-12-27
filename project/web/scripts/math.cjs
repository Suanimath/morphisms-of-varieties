/* Compile mathematics locally. No network requests or author-provided commands run. */
'use strict';
const katex = require('../assets/math/katex.min.js');
const readline = require('node:readline');
const parser = readline.createInterface({input:process.stdin, crlfDelay:Infinity});
const macros = {
  '\\PP':'\\mathbb{P}', '\\FF':'\\mathbb{F}', '\\CC':'\\mathbb{C}',
  '\\ZZ':'\\mathbb{Z}', '\\QQ':'\\mathbb{Q}', '\\RR':'\\mathbb{R}',
  '\\Perf':'\\operatorname{Perf}', '\\Mor':'\\operatorname{Mor}',
  '\\cO':'\\mathcal{O}', '\\Ku':'\\operatorname{Ku}'
};
parser.on('line', line => {
  const [id, expr, display] = JSON.parse(line);
  try {
    const html = katex.renderToString(expr, {
      macros:{...macros}, displayMode:display, output:'htmlAndMathml',
      strict:'ignore', trust:false, throwOnError:true, maxExpand:2000
    });
    process.stdout.write(JSON.stringify([id,html,null])+'\n');
  } catch (error) {
    process.stdout.write(JSON.stringify([id,null,error.message])+'\n');
  }
});
