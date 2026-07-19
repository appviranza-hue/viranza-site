/*
  Aprimoramento progressivo mínimo.
  Todo o conteúdo, navegação e catálogo funcionam sem este arquivo:
  o menu usa <details>/<summary> nativos e os acordeões do catálogo também.
  Este script apenas refina o comportamento quando JavaScript está disponível.
*/
(function () {
  "use strict";

  // Ano automático no rodapé
  var yearEl = document.querySelector("[data-current-year]");
  if (yearEl) {
    yearEl.textContent = new Date().getFullYear();
  }

  // Menu principal: fechar com Escape e ao clicar fora
  var navDetails = document.getElementById("nav-details");
  if (navDetails) {
    // Nome acessível dinâmico do botão de menu, conforme o estado aberto/fechado.
    // O evento "toggle" dispara tanto por clique do usuário quanto por mudanças
    // programáticas de navDetails.open (Escape, clique fora, clique em link),
    // então um único listener cobre todos os casos.
    var navToggle = navDetails.querySelector("summary.nav-toggle");
    navDetails.addEventListener("toggle", function () {
      if (navToggle) {
        navToggle.setAttribute(
          "aria-label",
          navDetails.open ? "Fechar menu de navegação" : "Abrir menu de navegação"
        );
      }
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && navDetails.open) {
        navDetails.open = false;
        var toggle = navDetails.querySelector("summary");
        if (toggle) toggle.focus();
      }
    });

    document.addEventListener("click", function (event) {
      if (navDetails.open && !navDetails.contains(event.target)) {
        navDetails.open = false;
      }
    });

    // Fecha o menu mobile ao navegar por um link do painel
    navDetails.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        if (window.matchMedia("(max-width: 1023px)").matches) {
          navDetails.open = false;
        }
      });
    });
  }

  // Fecha submenus de produtos ao clicar fora (desktop)
  document.querySelectorAll(".nav-submenu").forEach(function (submenu) {
    document.addEventListener("click", function (event) {
      if (submenu.open && !submenu.contains(event.target)) {
        submenu.open = false;
      }
    });
  });

  document.documentElement.classList.remove("no-js");
})();
