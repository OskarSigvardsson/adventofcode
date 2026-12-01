(use-modules
  (ice-9 textual-ports)
  (srfi srfi-69)
  (srfi srfi-1))

(define (read-lines filename)
  (string-split (call-with-input-file filename get-string-all) #\newline))

; returns a list of pairs with (key . count)
(define (tally entries)
  (let ([hash (make-hash-table)])
    (for-each
      (lambda (x) (hash-table-update!/default hash x (lambda (v) (+ v 1)) 0))
      entries)
    (hash-table->alist hash)))

(define (score ns) (apply * (take ns 3)))

(define input
  (filter-map string->number (read-lines "2026/inputs/day01-real.txt")))

(define sorted-ids
  (map car (sort (tally input) (lambda (a b) (> (cdr a) (cdr b))))))

(define part1 (score sorted-ids))
(define part2 (score (reverse sorted-ids)))

(format #t "Part 1: ~a\n" part1)
(format #t "Part 2: ~a\n" part2)
