document.getElementById("navbar-toggle").addEventListener("click", function () {
  var menu = document.getElementById("navbar-menu");
  var open = menu.classList.toggle("hidden");
  this.setAttribute("aria-expanded", String(!open));
});

// Cerrar al hacer clic en un enlace (navega a un ancla de la misma página)
document.getElementById("navbar-menu").addEventListener("click", function (e) {
  if (e.target.tagName === "A") {
    this.classList.add("hidden");
    document.getElementById("navbar-toggle").setAttribute("aria-expanded", "false");
  }
});
