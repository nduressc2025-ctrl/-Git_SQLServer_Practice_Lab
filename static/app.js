const form = document.querySelector("#productForm");
const message = document.querySelector("#message");
const rows = document.querySelector("#productRows");

async function loadProducts() {
  rows.innerHTML = '<tr><td colspan="3">Loading...</td></tr>';
  try {
    const response = await fetch("/api/products");
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Could not load products.");
    rows.innerHTML = "";
    if (data.length === 0) {
      rows.innerHTML = '<tr><td colspan="3">No products yet. Add one above.</td></tr>';
      return;
    }
    for (const product of data) {
      const tr = document.createElement("tr");
      const id = document.createElement("td");
      const name = document.createElement("td");
      const price = document.createElement("td");
      id.textContent = product.id;
      name.textContent = product.name;
      price.textContent = product.price.toFixed(2);
      tr.append(id, name, price);
      rows.appendChild(tr);
    }
  } catch (error) {
    rows.innerHTML = `<tr><td colspan="3">${error.message}</td></tr>`;
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  message.classList.remove("error");
  message.textContent = "Saving...";
  const payload = {
    name: document.querySelector("#name").value,
    price: document.querySelector("#price").value
  };
  try {
    const response = await fetch("/api/products", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Save failed.");
    message.textContent = result.message;
    form.reset();
    await loadProducts();
  } catch (error) {
    message.classList.add("error");
    message.textContent = error.message;
  }
});

document.querySelector("#refreshButton").addEventListener("click", loadProducts);
loadProducts();
