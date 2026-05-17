// Data injector for resume services
// This file handles data injection for the resume services page

// Quiz functionality 
window.openQuiz = function() {
    document.getElementById('quiz-modal').classList.remove('hidden');
    currentQuestionIndex = 0;
    updateQuizDisplay();
}

window.closeQuiz = function() {
    document.getElementById('quiz-modal').classList.add('hidden');
}

// Word duplication checker functionality
window.checkWordDuplication = function() {
    document.getElementById('wordDuplicationModal').classList.remove('hidden');
    document.getElementById('wordDuplicationModal').classList.add('flex', 'items-center', 'justify-center');
    document.getElementById('results').classList.add('hidden');
    document.getElementById('errorMessage').classList.add('hidden');
    document.getElementById('uploadProgress').classList.add('hidden');
    resetUpload();
}