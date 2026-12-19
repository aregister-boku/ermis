// Explicit developer-preview opt-in. No remote flag, storage or analytics dependencies.
(()=> {
  if(new URLSearchParams(location.search).get("hermes")!=="1")return;
  const intro=document.querySelector("#home .home-intro");
  if(!intro||document.getElementById("hermesPrototype"))return;
  const card=document.createElement("div");card.id="hermesPrototype";card.className="panel row";
  const img=document.createElement("img");img.src="characters/hermes/hermes-welcoming.webp";img.width=96;img.height=96;img.alt="";
  const details=document.createElement("div");const title=document.createElement("h3");title.textContent="Meet Hermes";
  const note=document.createElement("p");note.textContent="Try a short beginner conversation in Greek. Prototype: no saved history.";
  const link=document.createElement("a");link.href="conversation/index.html?release=24";link.className="btn";link.textContent="Start conversation";
  details.append(title,note,link);card.append(img,details);intro.after(card);
})();
