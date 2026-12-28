const API_BASE_URL = "http://127.0.0.1:5001";
const SHIPPING_FEE = 15000;

const CATEGORY_MAP = {
  1: { name: "Trà sữa", icon: "🧋" },
  2: { name: "Trà trái cây", icon: "🍑" },
  3: { name: "Cà phê", icon: "☕" },
  4: { name: "Đá xay", icon: "🍧" },
};

// Dữ liệu dự phòng chuẩn theo schema của Backend (chạy mượt ngay cả khi chưa bật Flask)
const FALLBACK_DRINKS = [
  { id: 1, name: "Trà Sữa Trân Châu Hoàng Gia", category: "Trà sữa", price: 35000, description: "Trà đen đậm vị kết hợp sữa tươi và trân châu dai giòn.", image: "assets/images/menu/tra-sua-tran-chau.jpg" },
  { id: 2, name: "Cà Phê Sữa Đá Sài Gòn", category: "Cà phê", price: 25000, description: "Cà phê phin truyền thống thơm lừng hòa quyện sữa đặc ngọt ngào.", image: "assets/images/menu/ca-phe-sua-da.jpg" },
  { id: 3, name: "Trà Đào Cam Sả", category: "Trà trái cây", price: 32000, description: "Trà thanh mát kết hợp đào miếng giòn tan và hương sả dễ chịu.", image: "assets/images/menu/tra-dao-cam-sa.jpg" },
  { id: 4, name: "Matcha Cookie Đá Xay", category: "Đá xay", price: 40000, description: "Bột matcha Nhật Bản nguyên chất xay mịn cùng bánh quy thơm béo.", image: "assets/images/menu/matcha-da-xay.jpg" },
  { id: 5, name: "Cà Phê Muối", category: "Cà phê", price: 29000, description: "Cà phê đậm đà phủ lớp kem muối béo mặn hài hòa.", image: "assets/images/menu/ca-phe-muoi.jpg" },
  { id: 6, name: "Trà Vải Hạt Chia", category: "Trà trái cây", price: 34000, description: "Trà thanh mát cùng vải tươi giòn ngọt và hạt chia.", image: "assets/images/menu/tra-vai-hat-chia.jpg" },
  { id: 7, name: "Bánh Croissant", category: "Bánh ngọt", price: 28000, description: "Bánh ngàn lớp giòn rụm bên ngoài, mềm thơm bơ sữa bên trong.", image: "assets/images/menu/banh-croissant.jpg" }
];

let allDrinks = [];
let selectedCategory = "all";
let searchKeyword = "";

function formatVND(amount) {
  return `${Number(amount).toLocaleString("vi-VN")} đ`;
}

function normalizeDrink(drink) {
  const catInfo = CATEGORY_MAP[drink.category_id] || { name: drink.category || "Đồ uống", icon: "🥤" };
  return {
    id: drink.id,
    name: drink.name,
    category_id: drink.category_id || 1,
    category: drink.category || catInfo.name,
    price: drink.price,
    icon: drink.icon || catInfo.icon,
    image: drink.image || drink.image_url || drink.img || "",
    description: drink.description || "Thức uống pha chế tươi mới mỗi ngày tại Fuba Drink.",
  };
}

// ================= 1. LOGIC TRANG MENU (menu.html) =================
async function initMenuPage() {
  const drinkGrid = document.getElementById("drink-grid");
  if (!drinkGrid) return;
  drinkGrid.innerHTML = Array.from({ length: 6 }, (_, i) => `
    <div class="bg-white rounded-2xl border border-amber-100 overflow-hidden" style="animation-delay:${i * 45}ms">
      <div class="h-48 fuba-skeleton"></div>
      <div class="p-5 space-y-3">
        <div class="h-4 w-2/3 rounded fuba-skeleton"></div>
        <div class="h-3 w-full rounded fuba-skeleton"></div>
        <div class="h-9 w-full rounded-xl fuba-skeleton mt-4"></div>
      </div>
    </div>
  `).join("");

  try {
    const response = await fetch(`${API_BASE_URL}/api/drinks`);
    if (!response.ok) throw new Error("API không phản hồi");
    const data = await response.json();
    allDrinks = data.map(normalizeDrink);
  } catch (error) {
    console.warn("Dùng dữ liệu mẫu dự phòng do Backend chưa chạy:", error);
    allDrinks = FALLBACK_DRINKS;
  }

  setupFilterAndSearch();
  renderFilteredDrinks();
}

function setupFilterAndSearch() {
  const searchInput = document.getElementById("search-input");
  if (searchInput) {
    searchInput.addEventListener("input", (e) => {
      searchKeyword = e.target.value.trim().toLowerCase();
      renderFilteredDrinks();
    });
  }

  const categoryButtons = document.querySelectorAll(".category-btn");
  categoryButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      categoryButtons.forEach((b) => {
        b.className = "category-btn bg-white text-gray-600 hover:bg-amber-50 px-5 py-2.5 rounded-full font-medium border border-gray-200 shadow-sm transition whitespace-nowrap";
      });
      btn.className = "category-btn bg-amber-600 text-white px-5 py-2.5 rounded-full font-medium shadow-sm transition whitespace-nowrap";

      selectedCategory = btn.dataset.category || "all";
      renderFilteredDrinks();
    });
  });
}

function renderFilteredDrinks() {
  const drinkGrid = document.getElementById("drink-grid");
  if (!drinkGrid) return;

  const filtered = allDrinks.filter((drink) => {
    const matchCategory = selectedCategory === "all" || drink.category === selectedCategory;
    const matchSearch = !searchKeyword || drink.name.toLowerCase().includes(searchKeyword);
    return matchCategory && matchSearch;
  });

  if (filtered.length === 0) {
    drinkGrid.innerHTML = `
      <div class="col-span-full text-center py-12 text-gray-500">
        Không tìm thấy món nước nào phù hợp với lựa chọn của bạn.
      </div>
    `;
    return;
  }

  drinkGrid.innerHTML = filtered.map((drink, idx) => {
    const delay = Math.min(idx * 45, 270);
    const fallbackImg = "assets/images/menu/placeholder-drink.svg";
    const imgSrc =
      (drink.image || drink.image_url || drink.img || (typeof window.getFubaDrinkImage === "function" ? window.getFubaDrinkImage(drink) : fallbackImg));
    const safeName = String(drink.name || "Món nước").replace(/"/g, "&quot;");
    const safeCategory = String(drink.category || "");
    const safeDesc = String(drink.description || "");
    return `
      <div class="group fuba-card bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden flex flex-col justify-between" style="animation-delay:${delay}ms">
        <div>
          <div class="h-48 bg-amber-100 overflow-hidden relative">
            <img
              src="${imgSrc}"
              alt="${safeName}"
              loading="lazy"
              class="fuba-card-img w-full h-full object-cover"
              onerror="this.onerror=null;this.src='${fallbackImg}';"
            />
            ${safeCategory ? `<span class="absolute top-3 left-3 px-2.5 py-1 rounded-full text-xs font-medium bg-white/90 text-amber-900 backdrop-blur-sm shadow-sm">${safeCategory}</span>` : ""}
          </div>
          <div class="p-5 pb-0">
            <span class="text-xs font-semibold text-amber-600 bg-amber-50 px-2.5 py-1 rounded-md">${safeCategory}</span>
            <h3 class="font-bold text-lg text-gray-900 mt-2">${drink.name || ""}</h3>
            <p class="text-gray-500 text-sm mt-1">${safeDesc}</p>
          </div>
        </div>
        <div class="p-5 pt-4 flex justify-between items-center">
          <span class="text-amber-600 font-bold text-lg">${formatVND(drink.price)}</span>
          <button data-add-btn="${drink.id}" onclick="handleAddToCart(${drink.id})" class="bg-amber-500 hover:bg-amber-600 active:scale-95 text-white px-4 py-2 rounded-xl text-sm font-medium transition shadow-sm">
            Chọn mua
          </button>
        </div>
      </div>
    `;
  }).join("");
}

// ================= 2. LOGIC GIỎ HÀNG (localStorage) =================
function getCart() {
  return JSON.parse(localStorage.getItem("fuba_cart")) || [];
}

function saveCart(cart) {
  localStorage.setItem("fuba_cart", JSON.stringify(cart));
  updateCartBadge();
}

function handleAddToCart(drinkId) {
  flashAddButton(drinkId);
  const drink = allDrinks.find((d) => d.id === drinkId);
  if (!drink) return;

  const cart = getCart();
  const existing = cart.find((item) => item.id === drink.id);

  if (existing) {
    existing.quantity += 1;
  } else {
    cart.push({
      id: drink.id,
      name: drink.name,
      price: drink.price,
      icon: drink.icon,
      note: "Size: M | Đường 100%, Đá 100%",
      quantity: 1,
    });
  }

  saveCart(cart);
  showToast(`Đã thêm "${drink.name}" vào giỏ hàng!`);
}

function changeQuantity(drinkId, delta) {
  let cart = getCart();
  const item = cart.find((i) => i.id === drinkId);
  if (!item) return;

  item.quantity += delta;
  if (item.quantity <= 0) {
    cart = cart.filter((i) => i.id !== drinkId);
  }

  saveCart(cart);
  renderCartPage();
}

function removeCartItem(drinkId) {
  const cart = getCart().filter((i) => i.id !== drinkId);
  saveCart(cart);
  renderCartPage();
}

function updateCartBadge() {
  const badge = document.getElementById("cart-count");
  if (!badge) return;
  badge.classList.remove("fuba-badge-pop");
  void badge.offsetWidth;
  badge.classList.add("fuba-badge-pop");
  const totalQty = getCart().reduce((sum, item) => sum + item.quantity, 0);
  badge.textContent = totalQty;
}

function flashAddButton(drinkId) {
  const btn = document.querySelector(`[data-add-btn="${drinkId}"]`);
  if (!btn) return;
  const prev = btn.dataset.prevLabel || btn.textContent;
  btn.dataset.prevLabel = prev;
  btn.textContent = "✓ Đã thêm";
  btn.classList.remove("bg-amber-500", "hover:bg-amber-600");
  btn.classList.add("bg-emerald-600");
  clearTimeout(btn._fubaTimer);
  btn._fubaTimer = setTimeout(() => {
    btn.textContent = prev;
    btn.classList.remove("bg-emerald-600");
    btn.classList.add("bg-amber-500", "hover:bg-amber-600");
  }, 800);
}

function showToast(message) {
  let toast = document.getElementById("fuba-toast");
  if (!toast) {
    toast = document.createElement("div");
    toast.id = "fuba-toast";
    toast.className = "fixed bottom-5 right-5 bg-gray-900 text-white px-5 py-3 rounded-xl shadow-lg text-sm font-medium z-50 transition-opacity duration-300";
    document.body.appendChild(toast);
  }
  toast.textContent = `✅ ${message}`;
  toast.style.opacity = "1";
  clearTimeout(window.__toastTimer);
  window.__toastTimer = setTimeout(() => {
    toast.style.opacity = "0";
  }, 2200);
}

// ================= 3. HIỂN THỊ TRANG GIỎ HÀNG (cart.html) =================
function renderCartPage() {
  const cartListEl = document.getElementById("cart-items-list");
  const subtotalEl = document.getElementById("cart-subtotal");
  const shippingEl = document.getElementById("cart-shipping");
  const totalEl = document.getElementById("cart-total");

  if (!cartListEl) return;

  const cart = getCart();
  if (cart.length === 0) {
    cartListEl.innerHTML = `
      <div class="bg-white p-8 rounded-2xl shadow-sm border border-gray-100 text-center">
        <p class="text-gray-500 mb-4">Giỏ hàng của bạn đang trống.</p>
        <a href="menu.html" class="inline-block bg-amber-500 hover:bg-amber-600 text-white px-6 py-2.5 rounded-xl font-medium transition">
          Quay lại chọn món
        </a>
      </div>
    `;
    if (subtotalEl) subtotalEl.textContent = "0 đ";
    if (shippingEl) shippingEl.textContent = "0 đ";
    if (totalEl) totalEl.textContent = "0 đ";
    return;
  }

  let subtotal = 0;
  cartListEl.innerHTML = cart.map((item) => {
    subtotal += item.price * item.quantity;
    return `
      <div class="bg-white p-5 rounded-2xl shadow-sm border border-gray-100 flex items-center justify-between gap-4">
        <div class="flex items-center space-x-4">
          <div class="w-16 h-16 bg-amber-100 rounded-xl flex items-center justify-center text-2xl shrink-0">${item.icon || "🧋"}</div>
          <div>
            <h3 class="font-bold text-gray-900">${item.name}</h3>
            <p class="text-sm text-gray-500">${item.note || "Size: M"}</p>
            <p class="text-amber-600 font-bold mt-1">${formatVND(item.price)}</p>
          </div>
        </div>
        <div class="flex items-center space-x-2">
          <button onclick="changeQuantity(${item.id}, -1)" class="w-8 h-8 rounded-lg bg-gray-100 hover:bg-amber-100 text-gray-600 font-bold transition">-</button>
          <span class="font-semibold px-2">${item.quantity}</span>
          <button onclick="changeQuantity(${item.id}, 1)" class="w-8 h-8 rounded-lg bg-gray-100 hover:bg-amber-100 text-gray-600 font-bold transition">+</button>
          <button onclick="removeCartItem(${item.id})" title="Xóa món" class="ml-2 text-gray-400 hover:text-red-500 px-2 py-1 text-sm font-semibold transition">✕</button>
        </div>
      </div>
    `;
  }).join("");

  if (subtotalEl) subtotalEl.textContent = formatVND(subtotal);
  if (shippingEl) shippingEl.textContent = formatVND(SHIPPING_FEE);
  if (totalEl) totalEl.textContent = formatVND(subtotal + SHIPPING_FEE);
}

document.addEventListener("DOMContentLoaded", () => {
  updateCartBadge();
  initMenuPage();
  renderCartPage();
});