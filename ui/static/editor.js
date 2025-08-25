class CodeEditor extends HTMLElement {
    constructor() {
        super();
        this.innerHTML = `
            <div class="editor" contenteditable></div>
            <div class="suggestions"></div>
        `;
        this.editor = this.querySelector('.editor');
        this.suggestions = this.querySelector('.suggestions');
        
        this.editor.addEventListener('input', () => this.updateSuggestions());
    }
    
    async updateSuggestions() {
        const code = this.editor.textContent;
        const pos = getCaretPosition(this.editor);
        const res = await fetch('/suggestions', {
            method: 'POST',
            body: JSON.stringify({code, line: pos.line, column: pos.col})
        });
        this.suggestions.innerHTML = await res.json();
    }
}
customElements.define('code-editor', CodeEditor);