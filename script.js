document.addEventListener('DOMContentLoaded', () => {
    // Add scroll shrink effect for navbar
    const navbar = document.querySelector('.navbar');

    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('shadow-sm');
            navbar.style.padding = '10px 0';
        } else {
            navbar.classList.remove('shadow-sm');
            navbar.style.padding = '15px 0';
        }
    });

    // Auto-hilight active nav link logic
    const currentPath = window.location.pathname.split("/").pop();
    const navLinks = document.querySelectorAll('.nav-link');

    navLinks.forEach(link => {
        // Remove active class from all first
        link.classList.remove('active');

        // Add active if matches path, or if path is empty/index.html and link is index.html
        if (link.getAttribute('href') === currentPath || (currentPath === '' && link.getAttribute('href') === 'index.html')) {
            link.classList.add('active');
        }
    });

    // Animate elements on scroll
    const observerOptions = {
        threshold: 0.1
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-fade-in');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    document.querySelectorAll('.card, .stats-card, .menu-item').forEach(el => {
        observer.observe(el);
    });

    // --- Cart System Logic ---
    window.cartState = {};

    window.updateCartUI = function() {
        let totalItems = 0;
        let totalPrice = 0;
        const cartContainer = document.getElementById('cart-items-container');
        if(cartContainer) cartContainer.innerHTML = '';
        
        for (const [name, data] of Object.entries(window.cartState)) {
            totalItems += data.quantity;
            totalPrice += data.price * data.quantity;
            
            if(cartContainer) {
                const escapedName = name.replace(/'/g, "\\'");
                cartContainer.innerHTML += `
                <div class="d-flex justify-content-between align-items-center border-bottom pb-2 mb-2">
                    <div class="d-flex align-items-center justify-content-center me-2">
                        <button class="btn btn-sm text-danger p-1" onclick="window.removeCartItem('${escapedName}')" title="Remove Item"><i class="fas fa-trash-alt"></i></button>
                    </div>
                    <div class="flex-grow-1">
                        <h6 class="mb-0 fw-bold">${name}</h6>
                        <small class="text-muted">Rs. ${data.price} x ${data.quantity}</small>
                    </div>
                    <div class="fw-bold text-danger">Rs. ${data.price * data.quantity}</div>
                </div>`;
            }
        }
        
        const cartHeaderTxtEl = document.getElementById('cart-total-header');
        if (cartHeaderTxtEl) {
            cartHeaderTxtEl.innerText = `Cart (${totalItems})`;
            // Hide bottom bar if 0 items, else show
            const bottomBar = cartHeaderTxtEl.closest('.position-fixed');
            if (totalItems === 0) {
                bottomBar.style.display = 'none';
            } else {
                bottomBar.style.display = 'block';
            }
        }
        
        const cartTotalAmountEl = document.getElementById('cart-total-amount');
        if (cartTotalAmountEl) cartTotalAmountEl.innerText = `Total: Rs. ${totalPrice}`;
        
        // update whatsapp link
        const waBtn = document.getElementById('whatsapp-checkout-btn');
        if(waBtn) {
            let text = "Hi Zubair Cafe, I would like to order:\n\n";
            for (const [name, data] of Object.entries(window.cartState)) {
                text += `- ${name} (${data.quantity} x Rs.${data.price})\n`;
            }
            text += `\nTotal: Rs. ${totalPrice}\n\nPlease let me know the preparation time and payment details!`;
            waBtn.href = `https://wa.me/11234567890?text=${encodeURIComponent(text)}`;
        }
    };

    window.removeCartItem = function(name) {
        if(window.cartState[name]) {
            window.cartState[name].quantity = 0;
            if(window.cartState[name].syncUI) {
                window.cartState[name].syncUI();
            } else {
                delete window.cartState[name];
                window.updateCartUI();
            }
        }
    };
    
    window.clearAllCart = function() {
        for (const name in window.cartState) {
            window.cartState[name].quantity = 0;
            if(window.cartState[name].syncUI) {
                window.cartState[name].syncUI();
            }
        }
        window.cartState = {};
        window.updateCartUI();
    };

    document.querySelectorAll('.btn-custom-red').forEach(btn => {
        if (btn.innerText.trim() === 'Add') {
            const itemContainer = btn.closest('.d-flex.align-items-center.justify-content-between');
            if (!itemContainer) return;
            const nameEl = itemContainer.querySelector('span.d-block.fw-bold');
            const priceEl = itemContainer.querySelector('span.fw-bold.text-danger');
            
            if (!nameEl || !priceEl) return;
            
            const name = nameEl.innerText.trim();
            const price = parseInt(priceEl.innerText.replace(/[^\d]/g, ''), 10);
            
            const btnContainer = document.createElement('div');
            btnContainer.className = 'd-flex justify-content-between align-items-center mt-2';
            btnContainer.innerHTML = `
                <button class="btn btn-sm btn-outline-danger rounded-circle p-0 decrease-btn" style="width: 28px; height: 28px; display: none; align-items: center; justify-content: center;"><i class="fas fa-minus"></i></button>
                <span class="fw-bold fs-5 qty-display mx-2" style="display: none;">0</span>
                <button class="btn btn-sm btn-custom-red rounded-pill px-3 add-btn">Add</button>
                <button class="btn btn-sm btn-outline-danger rounded-circle p-0 increase-btn" style="width: 28px; height: 28px; display: none; align-items: center; justify-content: center;"><i class="fas fa-plus"></i></button>
            `;
            
            itemContainer.replaceChild(btnContainer, btn);
            
            const addBtn = btnContainer.querySelector('.add-btn');
            const decBtn = btnContainer.querySelector('.decrease-btn');
            const incBtn = btnContainer.querySelector('.increase-btn');
            const qtyDisplay = btnContainer.querySelector('.qty-display');
            
            const hideAddShowCounters = () => {
                addBtn.style.display = 'none';
                decBtn.style.display = 'flex';
                incBtn.style.display = 'flex';
                qtyDisplay.style.display = 'inline-block';
            };
            
            const showAddHideCounters = () => {
                addBtn.style.display = 'inline-block';
                decBtn.style.display = 'none';
                incBtn.style.display = 'none';
                qtyDisplay.style.display = 'none';
            };
            
            const syncItem = () => {
                if(!window.cartState[name]) window.cartState[name] = { price, quantity: 0, syncUI: syncItem };
                const q = window.cartState[name].quantity;
                if (q > 0) {
                    hideAddShowCounters();
                    qtyDisplay.innerText = q;
                } else {
                    showAddHideCounters();
                    delete window.cartState[name];
                }
                window.updateCartUI();
            };
            
            addBtn.addEventListener('click', () => {
                if(!window.cartState[name]) window.cartState[name] = { price, quantity: 0, syncUI: syncItem };
                window.cartState[name].quantity++;
                syncItem();
            });
            
            incBtn.addEventListener('click', () => {
                window.cartState[name].quantity++;
                syncItem();
            });
            
            decBtn.addEventListener('click', () => {
                if(window.cartState[name].quantity > 0) window.cartState[name].quantity--;
                syncItem();
            });
        }
    });

    window.updateCartUI(); // Initial call
});
