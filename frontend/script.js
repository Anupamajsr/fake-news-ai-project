const API = "http://127.0.0.1:5000";

function toggleDark(){
  document.body.classList.toggle("dark");
}

function show(id){
  document.querySelectorAll("section").forEach(s => s.classList.add("hidden"));
  document.getElementById(id).classList.remove("hidden");
}

async function loadNews(){
  let res = await fetch(API + "/news");
  let data = await res.json();

  let grid = document.getElementById("newsGrid");
  let trending = document.getElementById("trending");

  grid.innerHTML = "";
  trending.innerHTML = "";

  data.forEach((n, i) => {

    let div = document.createElement("div");
    div.className = "card";

    div.innerHTML = `
      <h3>${n.title}</h3>
      <p>${n.description || ""}</p>
      <p><b>${n.prediction}</b> (${(n.confidence*100).toFixed(1)}%)</p>
      <a href="${n.url}" target="_blank">Read</a>
      <button onclick="bookmark('${n.title}')">⭐ Save</button>
    `;

    grid.appendChild(div);

    if(i < 5){
      let t = document.createElement("p");
      t.innerText = n.title;
      trending.appendChild(t);
    }
  });
}

async function analyze(){
  let text = document.getElementById("text").value;

  let res = await fetch(API + "/predict", {
    method:"POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({text})
  });

  let data = await res.json();

  document.getElementById("result").innerHTML =
    `<h3>${data.result}</h3><p>${(data.confidence*100).toFixed(2)}%</p>`;
}

async function bookmark(title){
  await fetch(API + "/bookmark", {
    method:"POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({title})
  });

  alert("Bookmarked!");
}

async function loadBookmarks(){
  show('bookmarkSection');

  let res = await fetch(API + "/bookmarks");
  let data = await res.json();

  document.getElementById("bookmarks").innerHTML =
    data.map(b => `<p>${b}</p>`).join("");
}

window.onload = loadNews;