/* Page à essayer seulement : le menu montre l'aide de la page choisie, les autres boutons disent où ils mènent. */
(function(){
var D=JSON.parse(document.getElementById('ai-donnees').textContent),par={},side=document.getElementById('side');D.rub.forEach(function(r){if(r.o&&!par[r.o])par[r.o]=r.i});par['Mes notes de frais']='charges-de-l-etablissement';par['Registre des achats']='livres-du-micro-entrepreneur';par['Ma caisse']='les-caisses';par['Balance']='grand-livre-et-balance';
var av=document.createElement('div');av.className='ai-avis';av.setAttribute('role','status');av.hidden=true;document.body.appendChild(av);var t;
function dit(x){av.textContent=x;av.hidden=false;clearTimeout(t);t=setTimeout(function(){av.hidden=true},4200)}
function ferme(){side.classList.remove('open');document.body.classList.remove('nav-open')}
function marque(){var h=decodeURIComponent(location.hash.slice(1)).replace(/^r-/,''),x=D.q.find(function(q){return q.i==h}),i=x?x.p:h;side.querySelectorAll('.ni').forEach(function(b){b.classList.toggle('on',par[b.dataset.nav]==i&&!!i)})}
document.addEventListener('click',function(e){var b=e.target.closest('button,a');if(e.target.closest('.scrim'))return ferme();if(!b)return;
 if(b.dataset.nav){ferme();var i=par[b.dataset.nav];if(i&&D.rub.some(function(r){return r.i==i})){location.hash='r-'+i;scrollTo(0,0)}else dit('Cette page n’a pas encore de réponse.')}
 else if(b.dataset.a=='nav'){side.classList.add('open');document.body.classList.add('nav-open')}
 else if(b.dataset.ouvre)dit('Dans PILIQI, ce bouton ouvre la page « '+b.dataset.ouvre+' ».');
 else if(b.dataset.a=='ecrire')dit('Dans PILIQI, ce bouton ouvre votre messagerie pour écrire à l’éditeur.');
 else if(b.dataset.a)dit('Ce bouton n’est pas relié dans cette page à essayer.');
 setTimeout(marque,0)});
addEventListener('hashchange',marque);marque();
})();
