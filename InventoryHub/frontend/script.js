const API_URL = "http://localhost:8000/items";

async function fetchItems() {
    const res = await fetch(API_URL);
    const items = await res.json();
    const table = document.getElementById("inventory-table");
    table.innerHTML = "";
    items.forEach(item => {
        table.innerHTML += `
            <tr>
                <td>${item.id}</td>
                <td>${item.name}</td>
                <td>${item.quantity}</td>
                <td>
                    <button onclick="deleteItem(${item.id})">Delete</button>
                    <button onclick="updateItemPrompt(${item.id}, '${item.name}', ${item.quantity})">Update</button>
                </td>
            </tr>
        `;
    });
}

async function addItem() {
    const name = document.getElementById("name").value;
    const quantity = parseInt(document.getElementById("quantity").value);
    await fetch(API_URL, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({name, quantity})
    });
    fetchItems();
}

async function deleteItem(id) {
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    fetchItems();
}

function updateItemPrompt(id, name, quantity) {
    const newName = prompt("Enter new name:", name);
    const newQuantity = parseInt(prompt("Enter new quantity:", quantity));
    updateItem(id, newName, newQuantity);
}

async function updateItem(id, name, quantity) {
    await fetch(`${API_URL}/${id}`, {
        method: "PUT",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({name, quantity})
    });
    fetchItems();
}

// Initial load
fetchItems();
