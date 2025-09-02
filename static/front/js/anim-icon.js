function isElementInViewport(element) {
  var rect = element.getBoundingClientRect();
  return (
      rect.bottom >= 0 &&
      rect.top <= (window.innerHeight || document.documentElement.clientHeight)
  );
}

var elements = document.querySelectorAll(".anim-respiration");
var iconElements = [
  document.querySelectorAll(".anim-icon"),
  document.querySelectorAll(".anim-icon2"),
  document.querySelectorAll(".anim-icon3"),
  document.querySelectorAll(".anim-icon4")
];

var iconTopClassList = [
  "anim-icon-top",
  "anim-icon-top2",
  "anim-icon-top3",
  "anim-icon-top4"
];

function handleScroll() {
  elements.forEach(function (element) {
    if (isElementInViewport(element)) {
      element.classList.add("animate");
    }
  });

  iconElements.forEach(function (iconList, index) {
    iconList.forEach(function (iconElement) {
      var iconRect = iconElement.getBoundingClientRect();
      if (iconRect.top >= 0 && iconRect.bottom <= (window.innerHeight || document.documentElement.clientHeight)) {
        iconElement.classList.add(iconTopClassList[index]);
      }
    });
  });
}

window.addEventListener("scroll", handleScroll);


// Animation block - startNow.blade.php
document.addEventListener('DOMContentLoaded', () => {
  const handL = document.querySelector('.hand_left');   // Ліва рука
  const handR = document.querySelector('.hand_right');  // Права рука
  const handBtn = document.querySelector('.btnHand');  // Права рука

  let hand_center = handBtn.offsetHeight; // Вичислення позиції в скроллі

  // Функція для оновлення значень при прокручуванні
  function updateScrollValues() {
    scrollTop = window.scrollY;
    if (scrollTop >= hand_center) {
      handL.classList.add('active');
      handR.classList.add('active');
    } else {
      handL.classList.remove('active');
      handR.classList.remove('active');
    }
  }

  // Запуск анімації при скроллі до даного блоку
  window.addEventListener('scroll', () => {
    updateScrollValues();
  });

  // Перезапуск анімації при поверненні до блоку
  updateScrollValues();
});


// Animation block - awards.blade.php
document.addEventListener('DOMContentLoaded', () => {
  const C1 = document.querySelector('.C1');
  const C2 = document.querySelector('.C2');
  const C3 = document.querySelector('.C3');
  const C4 = document.querySelector('.C4');


  let hand_center = C1.offsetTop + C1.offsetHeight / 2; // Вичислення позиції в скроллі

  // Функція для оновлення значень при прокручуванні
  function updateScrollValues() {
    scrollTop = window.scrollY;
    if (scrollTop >= hand_center) {
      C1.classList.add('active');
      C2.classList.add('active');
      C3.classList.add('active');
      C4.classList.add('active');
    } else {
      C1.classList.remove('active');
      C2.classList.remove('active');
      C3.classList.remove('active');
      C4.classList.remove('active');
    }
  }

  // Запуск анімації при скроллі до даного блоку
  window.addEventListener('scroll', () => {
    updateScrollValues();
  });

  // Перезапуск анімації при поверненні до блоку
  updateScrollValues();
});


// Animation block - whatsItAll.blade.php
document.addEventListener('DOMContentLoaded', () => {
  const card1 = document.querySelector('.card1');
  const card2 = document.querySelector('.card2');
  const card3 = document.querySelector('.card3');

  let hand_center = card1.offsetTop + card1.offsetHeight / 2; // Вичислення позиції в скроллі

  // Функція для оновлення значень при прокручуванні
  function updateScrollValues() {
    scrollTop = window.scrollY;
    if (scrollTop >= hand_center) {
      card1.classList.add('active');
      card2.classList.add('active');
      card3.classList.add('active');
    } else {
      card1.classList.remove('active');
      card2.classList.remove('active');
      card3.classList.remove('active');
    }
  }

  // Запуск анімації при скроллі до даного блоку
  window.addEventListener('scroll', () => {
    updateScrollValues();
  });

  // Перезапуск анімації при поверненні до блоку
  updateScrollValues();
});













































