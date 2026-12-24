const form = document.getElementById("userForm");
const rows = document.getElementById("rows");
const msg = document.getElementById("msg");
const count = document.getElementById("count");
const submitBtn = document.getElementById("submitBtn");
const cancelBtn = document.getElementById("cancelBtn");

function enterEditMode(u) {
  form.elements["id"].value = u.id;
  form.elements["name"].value = u.name;
  form.elements["fatherName"].value = u.fatherName;
  form.elements["email"].value = u.email;
  form.elements["phone"].value = u.phone;
  submitBtn.textContent = "Save changes";
  cancelBtn.hidden = false;
  clearErrors(); setMsg("", true);
  form.scrollIntoView({ behavior: "smooth" });
}

function exitEditMode() {
  form.reset();
  form.elements["id"].value = "";
  submitBtn.textContent = "Add user";
  cancelBtn.hidden = true;
}

cancelBtn.addEventListener("click", exitEditMode);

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
    [u.id, u.name, u.fatherName, u.email, u.phone, new Date(u.createdAt).toLocaleString()].forEach(v => {
      const td = document.createElement("td"); td.textContent = v; tr.append(td);
    });
    const editTd = document.createElement("td");
    const editBtn = document.createElement("button"); editBtn.textContent = "Edit";
    editBtn.onclick = () => enterEditMode(u);
    editTd.append(editBtn); tr.append(editTd);
    const td = document.createElement("td");
    const b = document.createElement("button"); b.textContent = "Delete";
    b.onclick = async () => {
      if (!confirm(`Delete ${u.name}?`)) return;
      await fetch(`/api/users/${u.id}`, { method: "DELETE" });
      if (form.elements["id"].value === String(u.id)) exitEditMode();
      loadUsers();
    };
    td.append(b); tr.append(td);
    return tr;
  }));
}

form.addEventListener("submit", async e => {
  e.preventDefault();
  clearErrors(); setMsg("", true);
  const editingId = form.elements["id"].value;
  const body = Object.fromEntries(new FormData(form));
  delete body.id;
  const url = editingId ? `/api/users/${editingId}` : "/api/users";
  const method = editingId ? "PUT" : "POST";
  try {
    const res = await fetch(url, {
      method, headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body)
    });
    const data = await res.json();
    if (!res.ok) {
      for (const [k, v] of Object.entries(data.errors || {})) {
        form.querySelector(`[data-for="${k}"]`).textContent = v;
        form.elements[k].classList.add("bad");
      }
      return;
    }
    exitEditMode();
    setMsg(editingId ? "User updated." : "User saved.", true);
    loadUsers();
  } catch { setMsg("Server not reachable.", false); }
});
loadUsers();
