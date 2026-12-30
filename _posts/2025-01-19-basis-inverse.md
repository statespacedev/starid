---
layout: post
title: "Maintain the basis inverse"
---

The alp book makes clear the nature of the breakthrough in coding and computing that took place at rand santa monica around 1953. Before, simplex had focused on a table or picture of numerical columns representing a problem. This table was what a human would naturally work on using pencil, paper, and desktop calculator. It was an accounting ledger and a human accountant performing a search of various 'table column combinations'. The unfortunate term 'tableau' refers to all of this.

The real problem was that this 'traditional accounting' approach had poor numerical accuracy when implemented on a digital computer. It was difficult to maintain the table accurately over many iterations because of numerical issues.

The solution was to 'maintain the basis inverse', instead of 'maintaining the table'. Switching to this approach created the 'revised' simplex. Instead of working in and maintaining a 'direct problem space', revised simplex switched over into an 'inverse problem space' and maintained that. This was a familiar strategy in aerospace computing as well.

At first, 'maintaining the basis inverse' meant the 'product form of the inverse', later the 'lu decomposition'. Lu decomposition was becoming standard, particularly in the world of dense matrices associated with engineering, the las book, Forsythe, moler, etc. Early simplex and the pfi direct 'naked inverse' matrix is somewhat special.

To be realistic for fifties simplex, the pfi has to be the focus. It was the standard well into the sixties. This was the orchard hays era. Simplex characteristics such as sparsity, column vectors and column major representations, and iterative column search, with columns entering and leaving the basis matrix, made the pfi reasonable and even 'natural'.

A sure sign of the pfi are the 'eta vectors'. An eta vector is a column of the basis inverse, and represents an 'elementary column matrix'. The basis inverse is composed of elementary column matrices, hence of eta vectors. This explanation makes clear how pfi is simply 'another decomposition', alongside decompositions such as lu.

For fifties hardware, eta vectors were ideal because they were a natural fit for magnetic tape. There wasn't enough random access memory, generally magnetic core. So tape was used as a 'slow memory'. The eta vectors, and hence the basis inverse, were kept on tape. The famous BTRAN and FTRAN stages of the revised simplex iteration accessed the tape eta vectors 'backwards' and 'forwards', respectively. In old films with scenes set in computation centers with rows of hulking tape drives, many of those spinning tapes are probably doing BTRAN and FTRAN. Dr. Strangelove is an excellent example. Group captain lionel mandrake has several closeups with an IBM 7090 and tape drives, probably doing BTRAN and FTRAN.
