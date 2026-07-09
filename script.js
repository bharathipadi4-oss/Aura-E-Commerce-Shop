let cart = [];

function addToCart(item) {
  cart.push(item);
  updateCart();
}

function updateCart() {
  let list = document.getElementById("cart");
  list.innerHTML = "";

  cart.forEach(product => {
    let li = document.createElement("li");
    li.textContent = product;
    list.appendChild(li);
  });
}