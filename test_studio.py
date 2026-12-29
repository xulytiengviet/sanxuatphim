import tempfile, unittest
from pathlib import Path
import studio
from unittest.mock import patch

class ProductionTest(unittest.TestCase):
    def test_gates(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(studio,'DATA',Path(tmp)):
            ident=studio.launch(dict(brief='Mẫu',seconds=15,auto=False,provider='Demo'))['id']
            p=Path(tmp)/ident
            def wait():
                self.assertTrue(studio.LOCK.acquire(timeout=120))
                studio.LOCK.release()
                return studio.read(p)
            s=wait()
            self.assertEqual((s['status'],s['step']),('review',2))
            s['rows'][0]['line']='Tôi đã nghe thấy tín hiệu.'
            studio.launch(dict(id=ident,rows=s['rows']))
            s=wait()
            self.assertEqual((s['status'],s['step']),('review',3))
            studio.launch(dict(id=ident))
            s=wait()
            self.assertEqual(s['status'],'done',s)
            self.assertIn('Tôi đã nghe', (p/'film.srt').read_text(encoding='utf8'))
            self.assertEqual(studio.probe(p,'film.mp4')['streams'][0]['height'],1280)

    def test_deepseek(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(studio,'DATA',Path(tmp)), patch.object(studio,'api') as api:
            api.return_value={'choices':[{'message':{'content':studio.json.dumps({'scenes':[dict(line='Câu mẫu',visual='Sea')]*3})}}]}
            ident=studio.launch(dict(brief='Biển',seconds=15,auto=False,provider='DeepSeek',ds='test-secret',web=False,images=False,voice=False))['id']
            self.assertTrue(studio.LOCK.acquire(timeout=10))
            studio.LOCK.release()
            state=studio.read(Path(tmp)/ident)
            self.assertEqual(state['step'],2)
            self.assertNotIn('test-secret',str(state))
            self.assertTrue(api.call_args.args[-1])
