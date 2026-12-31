let score = 0;
let timeLeft = 30;
let gameInterval;
let countdownInterval;

const box = document.getElementById('box');
const scoreDisplay = document.getElementById('score');
const timeDisplay = document.getElementById('time');
const gameArea = document.getElementById('game-area');

function startGame() {
  score = 0;
  timeLeft = 30;
  scoreDisplay.textContent = score;
  timeDisplay.textContent = timeLeft;
  box.style.display = 'block';

  moveBox();

  gameInterval = setInterval(moveBox, 1500);

  countdownInterval = setInterval(() => {
    timeLeft--;
    timeDisplay.textContent = timeLeft;

    if (timeLeft <= 0) {
      clearInterval(gameInterval);
      clearInterval(countdownInterval);
      box.style.display = 'none';
      alert(`Time's up! Your score: ${score}`);
    }
  }, 1000);
}

function moveBox() {
  const maxX = gameArea.clientWidth - box.offsetWidth;
  const maxY = gameArea.clientHeight - box.offsetHeight;

  const randomX = Math.floor(Math.random() * maxX);
  const randomY = Math.floor(Math.random() * maxY);

  box.style.left = `${randomX}px`;
  box.style.top = `${randomY}px`;
}

box.addEventListener('click', () => {
  score++;
  scoreDisplay.textContent = score;
  moveBox();
});
