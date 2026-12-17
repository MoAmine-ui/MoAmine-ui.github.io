# Run from a full clone. No worktree changes are made.
from pathlib import Path
import subprocess as sp,os
def git(*args):
    return sp.check_output(['git',*args],text=True).strip()
p=Path('game.py')
Path('evidence').mkdir(exist_ok=True)
os.environ.update(SDL_VIDEODRIVER='dummy',SDL_AUDIODRIVER='dummy')
import pygame as pg
for b in ['game-baseline','v1-double-speed','v2-background-colour','v3-year-2026']:
 ns={'__file__':str(p.resolve()),'__name__':'test'}
 exec(git('show','origin/'+b+':game.py'),ns)
 g=ns['Game'](); screen=ns['SCREEN']
 pg.event.post(pg.event.Event(pg.KEYDOWN,key=pg.K_SPACE));g.start_screen()
 if b.startswith('v3'):assert 'CAR GAME 2026' in git('show','origin/'+b+':game.py')
 assert g.enemy.speed==(6 if b.startswith('v1') else 3)
 g.player.move_left();assert g.player.current_lane==ns['LEFT_LANE']
 g.player.move_right();g.enemy.rect.center=(ns['LEFT_LANE'],180)
 g.road.draw(screen);g.enemy.draw(screen);g.player.draw(screen);g.scoreboard.draw(screen)
 assert tuple(screen.get_at((5,5)))[:3]==((20,85,180) if b.startswith('v2') else (0,150,0))
 assert screen.get_size()==(600,800)
 for i in range(3):
  g.enemy.rect.center=g.player.rect.center;g.check_collision()
 assert not g.running and g.scoreboard.lives==0
 pg.event.post(pg.event.Event(pg.KEYDOWN,key=pg.K_r));assert g.game_over()
 g.enemy.rect.top=801;assert g.enemy.move()
 for i in range(10):g.scoreboard.increase_score();g.scoreboard.increase_enemy_speed(g.enemy)
 assert g.scoreboard.high_score==10 and g.enemy.speed in (5,8)
 print(b,'PASS',git('rev-parse','origin/'+b))
pg.quit()


