(use-modules (ice-9 rdelim)
  (srfi srfi-69))

(define (read-lines filename)
  (call-with-input-file
    filename
    (lambda (port)
      (let loop ([line (read-line port)]
                 [acc '()])
        (if (eof-object? line)
          (reverse acc)
          (loop (read-line port) (cons line acc)))))))

; returns a list of pairs with (key . count) 
(define (count entries)
  (define hash (make-hash-table))
  (let loop ([entries entries])
    (cond
      [(null? entries) (hash-table-fold hash (lambda (k v prev) (cons (cons k v) prev)) '())]
      [else
        (hash-table-update! hash (car entries) (lambda (v) (+ v 1)) (lambda () 0))
        (loop (cdr entries))])))

(define input (map string->number (read-lines "2026/inputs/day01-real.txt")))

(define sorted-ids
  (map car (sort (count input) (lambda (a b) (> (cdr a) (cdr b))))))

(define (score ns) (* (car ns) (cadr ns) (caddr ns)))

(format #t "Part 1: ~s\n" (score sorted-ids))
(format #t "Part 2: ~s\n" (score (reverse sorted-ids)))
