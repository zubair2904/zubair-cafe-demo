import re

with open("menu.html", "r", encoding="utf-8") as f:
    html = f.read()

# I will replace the <section class="py-5"> block in menu.html
# with a new one that contains the categories and grid layout.

new_menu_section = """
<section class="py-5 bg-light pb-5 mb-5" style="border-radius: 40px 40px 0 0; margin-top: -30px; position: relative; z-index: 10;">
    <div class="container">

        <!-- Search Bar -->
        <div class="mb-3">
            <div class="position-relative">
                <input type="text" class="form-control rounded-pill border-danger ps-4 py-2" placeholder="Search dishes or categories">
            </div>
            <button class="btn btn-custom-red w-100 rounded-pill fw-bold mt-2">Search</button>
        </div>

        <!-- Categories horizontal scroll -->
        <div class="category-scroll overflow-auto scrollbar-hide py-3 mb-3 d-flex flex-nowrap gap-2" style="white-space: nowrap; -ms-overflow-style: none; scrollbar-width: none;">
            <button class="btn btn-custom-red rounded-pill px-4 flex-shrink-0 fw-bold">All</button>
            <button class="btn btn-outline-danger rounded-pill px-4 flex-shrink-0 bg-white">Pizza</button>
            <button class="btn btn-outline-danger rounded-pill px-4 flex-shrink-0 bg-white">Burger</button>
            <button class="btn btn-outline-danger rounded-pill px-4 flex-shrink-0 bg-white">Sandwich</button>
            <button class="btn btn-outline-danger rounded-pill px-4 flex-shrink-0 bg-white">Fries</button>
            <button class="btn btn-outline-danger rounded-pill px-4 flex-shrink-0 bg-white">Chilli</button>
            <button class="btn btn-outline-danger rounded-pill px-4 flex-shrink-0 bg-white">Main</button>
            <button class="btn btn-outline-danger rounded-pill px-4 flex-shrink-0 bg-white">Beverages</button>
        </div>

        <div class="row g-3">
            <!-- Item 1 Pizza -->
            <div class="col-6 col-md-4 col-lg-3">
                <div class="card h-100 border-0 shadow-sm rounded-4 menu-card bg-white position-relative">
                    <span class="position-absolute top-0 start-0 m-2 bg-white rounded p-1 shadow-sm d-flex align-items-center justify-content-center" style="z-index: 2; width: 24px; height: 24px;">
                        <i class="fas fa-circle text-success" style="font-size: 8px;"></i>
                        <span class="border border-success position-absolute" style="width: 16px; height: 16px; border-radius: 2px;"></span>
                    </span>
                    <img src="assets/pizza.png" class="card-img-top rounded-top-4" alt="Margherita Pizza (Small)" style="height: 140px; object-fit: cover;">
                    <div class="card-body p-3 d-flex flex-column text-center">
                        <h6 class="fw-bold text-danger mb-2">Margherita Pizza (Small)</h6>
                        <small class="text-muted d-block mb-3">Pizza</small>
                        <h5 class="fw-bold mb-3 mt-auto text-start">Rs. 119</h5>
                        
                        <div class="d-flex justify-content-between align-items-center w-100 mt-2">
                            <button class="btn btn-sm btn-outline-danger rounded-circle p-0" style="width: 28px; height: 28px;"><i class="fas fa-minus"></i></button>
                            <span class="fw-bold fs-5">1</span>
                            <button class="btn btn-sm btn-outline-danger rounded-circle p-0" style="width: 28px; height: 28px;"><i class="fas fa-plus"></i></button>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Item 2 Pizza -->
            <div class="col-6 col-md-4 col-lg-3">
                <div class="card h-100 border-0 shadow-sm rounded-4 menu-card bg-white position-relative">
                    <span class="position-absolute top-0 start-0 m-2 bg-white rounded p-1 shadow-sm d-flex align-items-center justify-content-center" style="z-index: 2; width: 24px; height: 24px;">
                        <i class="fas fa-circle text-success" style="font-size: 8px;"></i>
                        <span class="border border-success position-absolute" style="width: 16px; height: 16px; border-radius: 2px;"></span>
                    </span>
                    <img src="assets/pizza.png" class="card-img-top rounded-top-4" alt="Margherita Pizza (Medium)" style="height: 140px; object-fit: cover;">
                    <div class="card-body p-3 d-flex flex-column text-center">
                        <h6 class="fw-bold text-danger mb-2">Margherita Pizza (Medium)</h6>
                        <small class="text-muted d-block mb-3">Pizza</small>
                        <h5 class="fw-bold mb-3 mt-auto text-start">Rs. 229</h5>
                        
                        <div class="d-flex justify-content-between align-items-center w-100 mt-2">
                            <button class="btn btn-sm btn-outline-danger rounded-circle p-0" style="width: 28px; height: 28px;"><i class="fas fa-minus"></i></button>
                            <span class="fw-bold fs-5">1</span>
                            <button class="btn btn-sm btn-outline-danger rounded-circle p-0" style="width: 28px; height: 28px;"><i class="fas fa-plus"></i></button>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Item 3 Burger -->
            <div class="col-6 col-md-4 col-lg-3">
                <div class="card h-100 border-0 shadow-sm rounded-4 menu-card bg-white position-relative">
                    <span class="position-absolute top-0 start-0 m-2 bg-white rounded p-1 shadow-sm d-flex align-items-center justify-content-center" style="z-index: 2; width: 24px; height: 24px;">
                        <i class="fas fa-circle text-success" style="font-size: 8px;"></i>
                        <span class="border border-success position-absolute" style="width: 16px; height: 16px; border-radius: 2px;"></span>
                    </span>
                    <img src="assets/burger.png" class="card-img-top rounded-top-4" alt="Aloo Tikki Burger" style="height: 140px; object-fit: cover;">
                    <div class="card-body p-3 d-flex flex-column text-center">
                        <h6 class="fw-bold text-danger mb-2 text-start">Aloo Tikki Burger</h6>
                        <small class="text-muted d-block mb-3 text-start">Burger</small>
                        <h5 class="fw-bold mb-3 mt-auto text-start">Rs. 49</h5>
                        <button class="btn btn-custom-red w-100 rounded-pill fw-bold">Add</button>
                    </div>
                </div>
            </div>

            <!-- Item 4 Burger -->
            <div class="col-6 col-md-4 col-lg-3">
                <div class="card h-100 border-0 shadow-sm rounded-4 menu-card bg-white position-relative">
                    <span class="position-absolute top-0 start-0 m-2 bg-white rounded p-1 shadow-sm d-flex align-items-center justify-content-center" style="z-index: 2; width: 24px; height: 24px;">
                        <i class="fas fa-circle text-success" style="font-size: 8px;"></i>
                        <span class="border border-success position-absolute" style="width: 16px; height: 16px; border-radius: 2px;"></span>
                    </span>
                    <img src="assets/burger.png" class="card-img-top rounded-top-4" alt="Cheese Burger" style="height: 140px; object-fit: cover;">
                    <div class="card-body p-3 d-flex flex-column text-center">
                        <h6 class="fw-bold text-danger mb-2 text-start">Cheese Burger</h6>
                        <small class="text-muted d-block mb-3 text-start">Burger</small>
                        <h5 class="fw-bold mb-3 mt-auto text-start">Rs. 79</h5>
                        <button class="btn btn-custom-red w-100 rounded-pill fw-bold">Add</button>
                    </div>
                </div>
            </div>

            <!-- Item 5 Sandwich -->
            <div class="col-6 col-md-4 col-lg-3">
                <div class="card h-100 border-0 shadow-sm rounded-4 menu-card bg-white position-relative">
                    <span class="position-absolute top-0 start-0 m-2 bg-white rounded p-1 shadow-sm d-flex align-items-center justify-content-center" style="z-index: 2; width: 24px; height: 24px;">
                        <i class="fas fa-circle text-success" style="font-size: 8px;"></i>
                        <span class="border border-success position-absolute" style="width: 16px; height: 16px; border-radius: 2px;"></span>
                    </span>
                    <img src="assets/veggie_sandwich.png" class="card-img-top rounded-top-4" alt="Veggie Sandwich" style="height: 140px; object-fit: cover;">
                    <div class="card-body p-3 d-flex flex-column text-center">
                        <h6 class="fw-bold text-danger mb-2 text-start">Veggie Sandwich</h6>
                        <small class="text-muted d-block mb-3 text-start">Sandwich</small>
                        <h5 class="fw-bold mb-3 mt-auto text-start">Rs. 85</h5>
                        <button class="btn btn-custom-red w-100 rounded-pill fw-bold">Add</button>
                    </div>
                </div>
            </div>

            <!-- Item 6 Noodles -->
            <div class="col-6 col-md-4 col-lg-3">
                <div class="card h-100 border-0 shadow-sm rounded-4 menu-card bg-white position-relative">
                    <span class="position-absolute top-0 start-0 m-2 bg-white rounded p-1 shadow-sm d-flex align-items-center justify-content-center" style="z-index: 2; width: 24px; height: 24px;">
                        <i class="fas fa-circle text-success" style="font-size: 8px;"></i>
                        <span class="border border-success position-absolute" style="width: 16px; height: 16px; border-radius: 2px;"></span>
                    </span>
                    <img src="assets/hakka_noodles.png" class="card-img-top rounded-top-4" alt="Hakka Noodles" style="height: 140px; object-fit: cover;">
                    <div class="card-body p-3 d-flex flex-column text-center">
                        <h6 class="fw-bold text-danger mb-2 text-start">Hakka Noodles</h6>
                        <small class="text-muted d-block mb-3 text-start">Chinese</small>
                        <h5 class="fw-bold mb-3 mt-auto text-start">Rs. 120</h5>
                        <button class="btn btn-custom-red w-100 rounded-pill fw-bold">Add</button>
                    </div>
                </div>
            </div>

            <!-- Item 7 Main -->
            <div class="col-6 col-md-4 col-lg-3">
                <div class="card h-100 border-0 shadow-sm rounded-4 menu-card bg-white position-relative">
                    <span class="position-absolute top-0 start-0 m-2 bg-white rounded p-1 shadow-sm d-flex align-items-center justify-content-center" style="z-index: 2; width: 24px; height: 24px;">
                        <i class="fas fa-circle text-success" style="font-size: 8px;"></i>
                        <span class="border border-success position-absolute" style="width: 16px; height: 16px; border-radius: 2px;"></span>
                    </span>
                    <img src="assets/indian_food.png" class="card-img-top rounded-top-4" alt="Paneer Butter Masala" style="height: 140px; object-fit: cover;">
                    <div class="card-body p-3 d-flex flex-column text-center">
                        <h6 class="fw-bold text-danger mb-2 text-start">Paneer Butter Masala</h6>
                        <small class="text-muted d-block mb-3 text-start">Main Course</small>
                        <h5 class="fw-bold mb-3 mt-auto text-start">Rs. 250</h5>
                        <button class="btn btn-custom-red w-100 rounded-pill fw-bold">Add</button>
                    </div>
                </div>
            </div>

            <!-- Item 8 Beverage -->
            <div class="col-6 col-md-4 col-lg-3">
                <div class="card h-100 border-0 shadow-sm rounded-4 menu-card bg-white position-relative">
                    <span class="position-absolute top-0 start-0 m-2 bg-white rounded p-1 shadow-sm d-flex align-items-center justify-content-center" style="z-index: 2; width: 24px; height: 24px;">
                        <i class="fas fa-circle text-success" style="font-size: 8px;"></i>
                        <span class="border border-success position-absolute" style="width: 16px; height: 16px; border-radius: 2px;"></span>
                    </span>
                    <img src="assets/cold_coffee.png" class="card-img-top rounded-top-4" alt="Cold Coffee" style="height: 140px; object-fit: cover;">
                    <div class="card-body p-3 d-flex flex-column text-center">
                        <h6 class="fw-bold text-danger mb-2 text-start">Cold Coffee</h6>
                        <small class="text-muted d-block mb-3 text-start">Beverages</small>
                        <h5 class="fw-bold mb-3 mt-auto text-start">Rs. 109</h5>
                        <button class="btn btn-custom-red w-100 rounded-pill fw-bold">Add</button>
                    </div>
                </div>
            </div>

        </div>

    </div>
    
    <!-- Floating Cart Bar as per screenshot -->
    <div class="position-fixed bottom-0 start-0 w-100 border-top" style="z-index: 1000; background-color: var(--primary-red); padding: 15px;">
        <div class="container d-flex justify-content-between align-items-center">
            <h5 class="text-white mb-0 fw-bold">Cart (2)</h5>
            <button class="btn btn-light text-danger fw-bold rounded-pill px-4" data-bs-toggle="offcanvas" data-bs-target="#cartOffcanvas">View</button>
        </div>
    </div>
</section>
"""

# Now replace the old section
new_html = re.sub(r'<section class="py-5">.*?</section>', new_menu_section, html, flags=re.DOTALL)

with open("menu.html", "w", encoding="utf-8") as f:
    f.write(new_html)

print("Menu page layout replaced with image grid.")
