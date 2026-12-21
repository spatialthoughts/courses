// Find the elements on the page
const heading = document.querySelector('h2');
const button = document.querySelector('button');

// A function that makes each letter of the heading fall
function dropLetters() {
  const text = heading.textContent;
  heading.textContent = '';
  document.body.style.overflow = 'hidden'; // No scrollbar when letters fall

  for (const letter of text) {
    // Put each letter in its own <span> so it can move separately
    const span = document.createElement('span');
    span.textContent = letter;

    span.style.display = 'inline-block'; // Needed to move and rotate a <span>
    span.style.whiteSpace = 'pre'; // Keep the space between the words
    heading.append(span);

    // Move the letter below the bottom of the page, starting at a random time
    span.animate(
      { transform: 'translateY(100vh) rotate(180deg)' },
      { duration: 1500, delay: Math.random() * 1000, easing: 'ease-in', fill: 'forwards' }
    );
  }
}

// Run the function when the button is clicked
button.addEventListener('click', dropLetters);
