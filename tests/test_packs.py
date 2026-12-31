import os,sys,json,unittest
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit.packs import PACKS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class TestPacks(unittest.TestCase):
    def test_count(self): self.assertEqual(len(PACKS),66)
    def test_unique_slugs(self): self.assertEqual(len({p["slug"] for p in PACKS}),66)
    def test_files(self):
        for p in PACKS:
            for f in ["README.md","SKILL.md","pack.json","storyboard.md","prompt.txt","proof.png"]:
                self.assertTrue(os.path.getsize(os.path.join(ROOT,"styles",p["slug"],f))>200,f"{p['slug']}/{f}")
    def test_no_personal_data(self):
        banned=["gmail.com","@gmail","timeline.json","linimasa"]
        for p in PACKS:
            txt=open(os.path.join(ROOT,"styles",p["slug"],"SKILL.md"),encoding="utf-8").read().lower()
            for b in banned: self.assertNotIn(b,txt)
if __name__=="__main__": unittest.main()
