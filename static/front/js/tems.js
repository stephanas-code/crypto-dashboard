// Функция для добавления класса "black" к body
function addBlackClass() {
    document.body.classList.add('black');
  }
  
  // Функция для удаления класса "black" из body
  function removeBlackClass() {
    document.body.classList.remove('black');
  }
  
  // Обработчик клика на кнопку switcher1Right
  function handleSwitcher1RightClick() {
    addBlackClass();
    localStorage.setItem('bodyClass', 'black');
  }
  
  // Обработчик клика на кнопку switcher1Left
  function handleSwitcher1LeftClick() {
    removeBlackClass();
    localStorage.removeItem('bodyClass');
  }
  
  // Проверяем, есть ли сохраненное значение в localStorage
  window.addEventListener('DOMContentLoaded', () => {
    const savedClass = localStorage.getItem('bodyClass');
    if (savedClass === 'black') {
      addBlackClass();
    }
  });
  
  // Добавляем обработчики событий на кнопки
  const switcher1Right = document.querySelector('.switcher1Right');
  const switcher1Left = document.querySelector('.switcher1Left');
  
  switcher1Right.addEventListener('click', handleSwitcher1RightClick);
  switcher1Left.addEventListener('click', handleSwitcher1LeftClick);