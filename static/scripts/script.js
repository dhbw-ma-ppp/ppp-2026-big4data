const blackPieces = [`p`, `k`, `q`, `b`, `n`, `r`];
const whitePieces = [`P`, `K`, `Q`, `B`, `N`, `R`];
const files = {
    "a": 0,
    "b": 1,
    "c": 2,
    "d": 3,
    "e": 4,
    "f": 5,
    "g": 6,
    "h": 7
}
const ranks = {
    "1": 7,
    "2": 6,
    "3": 5,
    "4": 4,
    "5": 3,
    "6": 2,
    "7": 1,
    "8": 0
}

var playerSide = `white`;
var moves = [];
var enPassantFile = -1;
var enPassantRank = -1;
var depth = 0;
var board;

document.addEventListener("DOMContentLoaded", function () {
    createBoardOnPage();
    loadFENToBoard(`rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1`);
});

function createBoardOnPage() {
    let boardObj = document.getElementById(`board`);
    let tableObj = document.createElement(`table`);
    boardObj.appendChild(tableObj);
    tableObj.id = `boardTable`;
    
    for (let i = 0; i < 8; i++) {
        let triObj = document.createElement(`tr`);
        tableObj.appendChild(triObj);
        triObj.id = `rank${i}`

        for (let j = 0; j < 8; j++) {
            let tdijObj = document.createElement(`td`);
            triObj.appendChild(tdijObj);
            tdijObj.id = `tile${i}${j}`;
            tdijObj.classList.add(`tile`)
            tdijObj.classList.add(`${(i + j) % 2 ? `black` : `white`}`)
            
            let divijObj = document.createElement(`div`);
            tdijObj.appendChild(divijObj);
            divijObj.id = `piece${i}${j}`;
            divijObj.classList.add(`piece`);
        }
    }

    let playerSideObj = document.createElement(`p`);
    boardObj.appendChild(playerSideObj);
    playerSideObj.id = `playerSide`;
}

function loadFENToBoard(FEN) {
    board = []
    for (let i = 0; i < 8; i++) {
        board.push([]);
        for (let j = 0; j < 8; j++) {
            board[i].push(``);
        }
    }

    let setup = FEN.split(` `)[0].split(`/`);
    playerSide = FEN.split(` `)[1] == `w` ? `white` : `black`;

    var rank = 0;
    var file = 0;
    for (let i = 0; i < setup.length; i++) {
        file = 0;
        for (let j = 0; j < setup[i].length; j++) {
            if ([`1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`].includes(setup[i][j])) {
                file += parseInt(setup[i][j]);
            } else {
                board[rank][file] = setup[i][j];
                file++;
            }
        }
        rank++;
    }

    enPassantFile = files[FEN.split(` `)[3][0]];
    enPassantRank = ranks[FEN.split(` `)[3][0]];

    document.getElementById(`moveFeedback`).innerText = ``;

    drawBoardToPage();
}

function drawBoardToPage() {
    for (let i = 0; i < 8; i++) {
        for (let j = 0; j < 8; j++) {
            let pieceObj = document.getElementById(`piece${i}${j}`);
            pieceObj.className = `piece`
            switch (board[i][j]) {
                case `p`:
                    pieceObj.classList.add(`black`);
                    pieceObj.classList.add(`pawn`);
                    break;
                    
                case `k`:
                    pieceObj.classList.add(`black`);
                    pieceObj.classList.add(`king`);
                    break;

                case `q`:
                    pieceObj.classList.add(`black`);
                    pieceObj.classList.add(`queen`);
                    break;
                
                case `b`:
                    pieceObj.classList.add(`black`);
                    pieceObj.classList.add(`bishop`);
                    break;
                
                case `n`:
                    pieceObj.classList.add(`black`);
                    pieceObj.classList.add(`knight`);
                    break;
                
                case `r`:
                    pieceObj.classList.add(`black`);
                    pieceObj.classList.add(`rook`);
                    break;

                case `P`:
                    pieceObj.classList.add(`white`);
                    pieceObj.classList.add(`pawn`);
                    break;
                
                case `K`:
                    pieceObj.classList.add(`white`);
                    pieceObj.classList.add(`king`);
                    break;

                case `Q`:
                    pieceObj.classList.add(`white`);
                    pieceObj.classList.add(`queen`);
                    break;
                
                case `B`:
                    pieceObj.classList.add(`white`);
                    pieceObj.classList.add(`bishop`);
                    break;
                
                case `N`:
                    pieceObj.classList.add(`white`);
                    pieceObj.classList.add(`knight`);
                    break;
                
                case `R`:
                    pieceObj.classList.add(`white`);
                    pieceObj.classList.add(`rook`);
                    break;
                
                default:
                    break;
            }
        }
    }
    document.getElementById(`playerSide`).textContent = `You are playing ${playerSide}.`
}

async function getPuzzleById() {
    let id = document.getElementById(`inputId`).value;

    if (id == ``) {
        return;
    }

    let response = await fetch(`/puzzles/${id}`);
    let puzzle = await response.json();

    moves = puzzle.Moves;
    
    loadFENToBoard(puzzle.FEN);
}

async function getPuzzleByTaD() {
    let theme = document.getElementById(`inputTheme`).value;
    let difficulty = document.getElementById(`inputDifficulty`).value;
    
    let response = await fetch(`/puzzles?${difficulty ? `difficulty=`.concat(difficulty) : ``}${difficulty && theme ? `&` : `` }${theme ? `theme=`.concat(theme) : ``}`);
    let puzzle = await response.json();

    moves = puzzle.Moves;

    loadFENToBoard(puzzle.FEN);
}

function move() {
    let move = document.getElementById(`inputMove`).value;
    document.getElementById(`inputMove`).value = ``;
    let moveFeedbackObj = document.getElementById(`moveFeedback`);
    if (!move.match(/^[a-h][1-8][a-h][1-8]$/i)) {
        moveFeedbackObj.innerText = `invalid move. please enter a valid move (e.g. a2a4)`
        return;
    }
    
    if (move != moves[depth]) {
        moveFeedbackObj.innerText = `incorrect move.`;
        return;
    }

    updateBoard(move);
    moveFeedbackObj.innerText = `correct move.`;
    depth++;
    
    if (depth == moves.length) {
        moveFeedbackObj.innerText = `congrats, you solved the puzzle!`
    }

    // enemy move
    setTimeout(enemyMove, 2000);
    
    function enemyMove(){
        updateBoard(moves[depth++]);
        
        if (depth == moves.length) {
            moveFeedbackObj.innerText = `congrats, you solved the puzzle!`
        }
    }
}

function updateBoard(move) {
    let startFile = files[move[0]];
    let startRank = ranks[move[1]];
    let endFile = files[move[2]];
    let endRank = ranks[move[3]];

    board[endRank][endFile] = board[startRank][startFile];
    board[startRank][startFile] = ``;

    // en passant
    if (endFile == enPassantFile && endRank == enPassantRank) {
        if (endRank == 1) {
            board[endRank + 1][endFile] = ``;
        } else if (endRank == 6) {
            board[endRank - 1][endFile] = ``;
        }
    }
    
    if (board[endRank][endFile] == `P` && endRank == startRank - 2) {
        enPassantFile = endFile;
        enPassantRank = endRank + 1;
    } else if (board[endRank][endFile] == `p` && endRank == startRank + 2) {
        enPassantFile = endFile;
        enPassantRank = endRank - 1;
    } else {
        enPassantFile = -1;
        enPassantRank = -1;
    }

    // castling
    if (board[endRank][endFile] == `K` && endFile == startFile - 2) {
        board[endRank][endFile + 1] = `R`;
        board[7][0] = ``;
    } else if (board[endRank][endFile] == `K` && endFile == startFile + 2) {
        board[endRank][endFile - 1] = `R`;
        board[7][7] = ``;
    } else if (board[endRank][endFile] == `k` && endFile == startFile - 2) {
        board[endRank][endFile + 1] = `r`;
        board[0][0] = ``;
    } else if (board[endRank][endFile] == `k` && endFile == startFile + 2) {
        board[endRank][endFile - 1] = `r`;
        board[0][7] = ``;
    }

    drawBoardToPage();
}