// HAMAi capability router — dependency-free, fail closed.
const capabilities = [
 {id:"sam-audio",task:"target-separation",runtime:"gpu",access:"gated",verified:false},
 {id:"audiosep",task:"target-separation",runtime:"gpu",access:"weights-required",verified:false},
 {id:"demucs",task:"group-separation",runtime:"cpu-or-gpu",access:"weights-required",verified:false},
 {id:"basic-pitch",task:"transcription",runtime:"cpu",access:"weights-required",verified:false},
 {id:"fluidsynth",task:"render",runtime:"cpu",access:"soundfont-required",verified:false}
];
function route(task, available = [], evidence = {}) {
 const candidates = capabilities.filter(c=>c.task===task).map(c=>({...c,ready:available.includes(c.id)&&evidence[c.id]?.tested===true&&evidence[c.id]?.licenseReviewed===true&&evidence[c.id]?.cost===0}));
 return {task,status:candidates.some(c=>c.ready)?"ready":"blocked",selected:candidates.find(c=>c.ready)?.id??null,candidates};
}
function replacementGate(e) {
 const required=["targetIsolated","residualAuditioned","timingVerified","replacementAuditioned"];
 return {accepted:required.every(k=>e?.[k]===true),missing:required.filter(k=>e?.[k]!==true)};
}
module.exports={capabilities,route,replacementGate};
