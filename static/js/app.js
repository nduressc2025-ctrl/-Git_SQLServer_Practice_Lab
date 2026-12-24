const form = document.getElementById("userForm");
const rows = document.getElementById("rows");
const msg = document.getElementById("msg");
const count = document.getElementById("count");

function setMsg(text, ok) { msg.textContent = text; msg.className = ok ? "ok" : "fail"; }
function clearErrors() {
  form.querySelectorAll(".err").forEach(e => e.textContent = "");
  form.querySelectorAll("input").forEach(i => i.classList.remove("bad"));
}

async function loadUsers() {
  const res = await fetch("/api/users");
  if (!res.ok) { setMsg("Could not load users.", false); return; }
  const users = await res.json();
  count.textContent = `(${users.length})`;
  rows.replaceChildren(...users.map(u => {
    const tr = document.createElement("tr");
    [u.id, u.name, u.email, u.phone, new Date(u.createdAt).toLocaleString()].forEach(v => {
      const td = document.createElement("td"); td.textContent = v; tr.append(td);
    });
    const td = document.createElement("td");
    const b = document.createElement("button"); b.textContent = "Delete";
    b.onclick = async () => {
      if (!confirm(`Delete ${u.name}?`)) return;
      await fetch(`/api/users/${u.id}`, { method: "DELETE" });
      loadUsers();
    };
    td.append(b); tr.append(td);
    return tr;
  }));
}

form.addEventListener("submit", async e => {
  e.preventDefault();
  clearErrors(); setMsg("", true);
  const body = Object.fromEntries(new FormData(form));
  try {
    const res = await fetch("/api/users", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body)
    });
    const data = await res.json();
    if (!res.ok) {
      for (const [k, v] of Object.entries(data.errors || {})) {
        form.querySelector(`[data-for=${k}]`).textContent = v;
        form.elements[k].classList.add("bad");
      }
      return;
    }
    form.reset(); setMsg("User saved.", true); loadUsers();
  } catch { setMsg("Server not reachable.", false); }
});

loadUsers();
