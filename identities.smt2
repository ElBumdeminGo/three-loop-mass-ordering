; Real polynomial checks accompanying the three-loop note.
; In each section a counterexample is requested. Expected: six unsat answers.
; The spectral theorem and interpretation of the inputs are in the paper.
(set-logic QF_NRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const d Real)
(declare-const h Real)
(declare-const u Real)
(declare-const v Real)
(declare-const w Real)
(declare-const r Real)
(define-fun sq ((a Real)) Real (* a a))
(define-fun cube ((a Real)) Real (* a a a))
(define-fun score ((a Real) (b Real) (c Real)) Real
  (+ (sq a) (sq b) (sq c) (* a b c)))
(define-fun det ((a Real) (b Real) (c Real) (p Real) (q Real) (s Real)
                (l Real) (m Real) (n Real)) Real
  (+ (* a (- (* q n) (* s m))) (* b (- (* s l) (* p n)))
     (* c (- (* p m) (* q l)))))
(define-fun poly ((t Real) (a Real) (b Real) (c Real)) Real
  (det t (- a) (- b) (- a) t (- c) (- b) (- c) t))

; 1. Full characteristic polynomial.
(push 1)
(assert (distinct (poly r x y z)
  (- (cube r) (* r (+ (sq x) (sq y) (sq z))) (* 2 x y z))))
(check-sat)
(pop 1)

; 2. Sign test at the reference, on the slice and on the Section 8 families.
(define-fun dh () Real (- 1 (/ (sq h) 8)))
(push 1)
(assert (or (distinct (poly 2 x y z) (* 2 (- 4 (score x y z))))
            (distinct (poly 2 1 (+ d h) (- d h)) (* 2 (- (* 3 (- 1 (sq d))) (sq h))))
            (distinct (* 32 (poly 2 1 (+ dh h) (- dh h)))
                      (- (+ (* 16 (sq h)) (* 3 (sq (sq h))))))))
(check-sat)
(pop 1)

; 3. Completion of squares for 2 I - C. Both sides scaled by 6.
(push 1)
(assert (distinct
  (* 12 (- (+ (sq u) (sq v) (sq w)) (* u v) (* (+ d h) u w) (* (- d h) v w)))
  (+ (* 3 (sq (- (+ u v) (* 2 d w))))
     (sq (- (* 3 (- u v)) (* 2 h w)))
     (* 4 (- (* 3 (- 1 (sq d))) (sq h)) (sq w)))))
(check-sat)
(pop 1)

; 4. Both signs throughout the rotation family. d > 0, h > 0, d^2 > 6/7.
(push 1)
(assert (> d 0))
(assert (> h 0))
(assert (> (* 7 (sq d)) 6))
(assert (= (sq h) (* 6 (- 1 (sq d)))))
(assert (not (and (< d 1) (< h d) (< (+ 1 d d) 3)
                  (> (poly 2 1 d d) 0)
                  (< (poly 2 1 (+ d h) (- d h)) 0)
                  (> (poly 3 1 d d) 0)
                  (> (poly 3 1 (+ d h) (- d h)) 0))))
(check-sat)
(pop 1)

; 5. Fixed mean m and squared spread s2. Deviations x,y,b sum to zero.
(declare-const m Real)
(define-fun b () Real (- (+ x y)))
(define-fun s2 () Real (/ (+ (sq x) (sq y) (sq b)) 6))
(define-fun P () Real (* x y b))
(push 1)
(assert (or
 (distinct (score (+ m x) (+ m y) (+ m b))
           (+ (* 3 (sq m)) (cube m) (* (- 6 (* 3 m)) s2) P))
 (distinct (* (sq (- x y)) (sq (- y b)) (sq (- b x)))
           (* 27 (- (* 4 (cube s2)) (sq P))))))
(check-sat)
(pop 1)

; 6. Upper endpoint factorization, s is the nonnegative spread in the note.
(declare-const s Real)
(push 1)
(assert (distinct
  (- 4 (score (+ m (* 2 s)) (- m s) (- m s)))
  (* (+ 2 m (* 2 s)) (- (* 3 (- 1 m)) (sq (+ s (- 1 m)))))))
(check-sat)
(pop 1)
(exit)
