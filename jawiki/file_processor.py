import itertools
import multiprocessing as mp
import time


class FileProcessor:
    def run(self, srcfname: str, worker, writer):
        t0 = time.time()
        with open(srcfname, "r", encoding="utf-8") as fp, mp.Pool() as pool:
            # imap は入力順に結果を返すので、出力の並びが実行ごとに変わらない。
            for finished_cnt, results in enumerate(pool.imap(worker, self.read_chunks(fp)), start=1):
                for result in results:
                    writer(result)
                print(f"{finished_cnt} chunks finished")
        print(f"Converted in {str(time.time() - t0)} seconds")

    def read_chunks(self, fp, chunksize=20000):
        while chunk := list(itertools.islice(fp, chunksize)):
            yield chunk
