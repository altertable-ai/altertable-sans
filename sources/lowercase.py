"""Compatible filled outline masters for letters with optically adjusted strokes."""
from fontTools.pens.recordingPen import RecordingPen, lerpRecordings, replayRecording
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from shapely.geometry import Polygon


def master(path, transform=None):
    pen = RecordingPen()
    parse_path(path, TransformPen(pen, transform) if transform is not None else pen)
    return pen.value


def master_pair(light, bold, transform=None):
    return master(light, transform), master(bold, transform)


def interpolate_outline(masters, stroke, pen):
    # Text Light and Bold use 74- and 132-unit stems. Display is between them.
    amount = (stroke - 74) / (132 - 74)
    replayRecording(lerpRecordings(*masters, amount), pen)
    outer, *counters = pen.paths
    return Polygon(outer, counters)


# The flat floor of the eye and the underside of the bar have independent
# heights. This keeps the heavy e in balance with the lighter bowl of the a.
E_MASTERS = (master("""
    M279 550 C418 550 504 440 504 277 V247 H113
    C120 132 183 61 282 61 C352 61 401 87 438 129 L493 91
    C448 28 375 -9 283 -9 C135 -9 41 98 41 265
    C41 434 138 550 279 550 Z
    M279 483 C190 483 126 415 114 310 H431
    C425 411 369 483 279 483 Z
"""), master("""
    M284 550 C439 550 533 439 533 272 V205 H157
    C169 144 217 104 294 104 C361 104 410 126 454 164 L513 82
    C461 28 384 -5 287 -5 C132 -5 31 98 31 264
    C31 438 130 550 284 550 Z
    M284 438 C219 438 172 390 158 306 H407
    C400 387 354 438 284 438 Z
"""))


# The upper-right join tapers before meeting the stem. A diagonal terminal
# leaves an opening between the returning descender and the base of the bowl.
G_MASTERS = (master("""
    M251 550 C327 550 385 508 419 446 L422 540 H491 V-34
    C491 -156 407 -222 277 -222 C192 -222 119 -193 68 -143 L112 -91
    C155 -130 210 -152 277 -152 C374 -152 419 -106 419 -30 V84
    C383 22 326 -8 251 -8 C126 -8 51 98 51 263
    C51 436 130 550 251 550 Z
    M267 479 C181 479 126 391 126 265 C126 138 180 62 267 62
    C357 62 419 141 419 266 C419 394 361 479 267 479 Z
"""), master("""
    M250 550 C320 550 373 517 403 466 L407 540 H519 V-32
    C519 -168 425 -240 273 -240 C171 -240 87 -209 32 -152 L103 -72
    C147 -111 203 -132 271 -132 C355 -132 394 -92 394 -20 V68
    C359 20 308 -6 241 -6 C106 -6 28 101 28 263
    C28 435 112 550 250 550 Z
    M274 441 C196 441 154 369 154 266 C154 166 193 103 274 103
    C351 103 397 167 397 266 C397 373 352 441 274 441 Z
"""))


def stemmed_bowl(bottom, top, *, mirrored=False):
    """The b, d, p, q and thorn share a bowl and two independently cut stem joins."""
    return master_pair(f"""
    M50 {bottom} H124 V77 C157 25 210 -9 281 -9
    C421 -9 520 103 520 267 C520 435 425 550 285 550
    C210 550 156 512 124 459 V{top} H50 Z
    M274 480 C380 480 445 390 445 267 C445 141 379 61 276 61
    C182 61 124 142 124 267 C124 391 183 480 274 480 Z
    """, f"""
    M28 {bottom} H160 V64 C195 16 244 -8 306 -8
    C454 -8 546 103 546 266 C546 438 455 550 310 550
    C245 550 193 521 160 473 V{top} H28 Z
    M287 438 C364 438 414 373 414 267 C414 165 365 103 286 103
    C207 103 159 168 159 266 C159 369 207 438 287 438 Z
    """, (-1, 0, 0, 1, 580, 0) if mirrored else None)


O_MASTERS = master_pair("""
    M284 550 C423 550 518 438 518 272 C518 106 427 -9 284 -9
    C140 -9 49 102 49 272 C49 437 141 550 284 550 Z
    M284 481 C184 481 123 392 123 272 C123 143 185 60 284 60
    C383 60 444 145 444 272 C444 393 383 481 284 481 Z
""", """
    M286 550 C440 550 546 435 546 270 C546 103 442 -8 286 -8
    C131 -8 26 101 26 270 C26 438 130 550 286 550 Z
    M286 438 C206 438 157 370 157 270 C157 167 208 104 286 104
    C366 104 415 168 415 270 C415 370 365 438 286 438 Z
""")


C_MASTERS = master_pair("""
    M277 550 C378 550 453 493 485 410 L417 386
    C395 445 346 481 278 481 C180 481 123 391 123 272
    C123 144 180 60 280 60 C346 60 397 96 422 159 L489 134
    C455 46 380 -9 279 -9 C139 -9 49 101 49 271 C49 434 142 550 277 550 Z
""", """
    M280 550 C394 550 481 487 515 390 L400 356
    C379 408 339 439 282 439 C201 439 155 370 155 268
    C155 164 203 103 285 103 C344 103 386 138 408 192 L520 155
    C486 57 396 -8 282 -8 C128 -8 25 102 25 268 C25 438 130 550 280 550 Z
""")


def shoulder(top, *, inverted=False, descending=False):
    """The h, n, u and eng share the shoulder, counter and full stem widths."""
    light_leg = ('V-56 C430 -122 400 -153 346 -153 H329 V-222 H350 '
                 'C449 -222 504 -166 504 -58') if descending else 'V0 H504'
    bold_leg = ('V-48 C402 -94 379 -113 341 -113 H315 V-223 H348 '
                'C468 -223 534 -161 534 -50') if descending else 'V0 H534'
    return master_pair(f"""
    M50 0 H124 V308 C124 405 184 480 281 480
    C371 480 430 422 430 323 {light_leg} V332
    C504 472 425 550 303 550 C222 550 160 510 124 450 V{top} H50 Z
    """, f"""
    M28 0 H160 V305 C160 387 213 438 286 438
    C363 438 402 388 402 308 {bold_leg} V324
    C534 465 458 550 331 550 C256 550 195 518 160 463 V{top} H28 Z
    """, (-1, 0, 0, -1, 580, 540) if inverted else None)


M_MASTERS = master_pair("""
    M50 0 H124 V308 C124 410 177 480 256 480 C336 480 379 419 379 326
    V0 H451 V307 C451 407 504 480 585 480 C663 480 711 420 711 326
    V0 H785 V338 C785 475 715 550 613 550 C534 550 470 507 435 437
    C409 507 355 550 280 550 C213 550 158 512 124 455 V540 H50 Z
""", """
    M28 0 H160 V304 C160 387 206 438 267 438 C331 438 362 391 362 315
    V0 H488 V304 C488 386 534 438 597 438 C657 438 688 391 688 315
    V0 H820 V332 C820 466 755 550 642 550 C564 550 499 513 461 451
    C432 515 375 550 303 550 C241 550 190 517 160 467 V540 H28 Z
""")


Y_MASTERS = master_pair("""
    M47 540 H126 L278 106 L430 540 H508 L305 -22
    C254 -161 216 -220 103 -220 H76 V-151 H101
    C171 -151 197 -112 232 -23 L247 13 Z
""", """
    M30 540 H170 L295 161 L422 540 H554 L353 -25
    C300 -168 255 -223 122 -223 H80 V-117 H115
    C181 -117 208 -93 233 -37 L248 -3 Z
""")


S_MASTERS = master_pair("""
    M461 430 L398 400 C378 452 333 481 264 481
    C186 481 138 446 138 397 C138 356 167 335 250 312 L304 297
    C418 266 466 224 466 149 C466 53 386 -9 264 -9
    C147 -9 68 43 45 131 L112 151 C131 91 184 58 266 58
    C346 58 392 91 392 141 C392 186 359 210 278 232 L222 247
    C114 277 64 319 64 391 C64 486 144 550 262 550
    C365 550 437 501 461 430 Z
""", """
    M493 414 L389 375 C367 422 325 449 266 449
    C205 449 172 426 172 391 C172 357 199 342 265 324 L323 309
    C440 278 495 230 495 152 C495 54 407 -8 268 -8
    C143 -8 56 41 22 133 L130 174 C150 122 199 94 269 94
    C338 94 377 119 377 155 C377 187 347 198 277 216 L219 231
    C111 259 55 317 55 394 C55 487 138 550 266 550
    C384 550 465 503 493 414 Z
""")


X_MASTERS = master_pair("""
    M48 540 H135 L263 332 L391 540 H476 L306 278 L489 0 H401
    L260 220 L122 0 H38 L216 276 Z
""", """
    M31 540 H181 L284 374 L389 540 H531 L359 279 L540 0 H389
    L274 182 L153 0 H24 L199 278 Z
""")


Z_MASTERS = master_pair("""
    M66 540 H458 V481 L147 66 H464 V0 H47 V60 L363 473 H66 Z
""", """
    M62 540 H511 V444 L239 106 H515 V0 H38 V93 L310 434 H62 Z
""")


J_MASTERS = master_pair("""
    M118 540 H192 V-59 C192 -167 136 -222 39 -222 H19 V-153 H34
    C91 -153 118 -121 118 -54 Z
""", """
    M89 540 H221 V-51 C221 -162 157 -223 48 -223 H10 V-115 H34
    C69 -115 89 -89 89 -42 Z
""")
