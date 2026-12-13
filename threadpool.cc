include <iostream>
#include <vector>
#include <queue>
#include <thread>
#include <mutex>
#include <condition_variable>
#include <functional>

class ThreadPool {
public:
    explicit ThreadPool(size_t n) : stop_(false) {
        for (size_t i = 0; i < n; ++i) {
            workers_.emplace_back([this] {
                while (true) {
                    std::function<void()> task;
                    {
                        std::unique_lock<std::mutex> lock(mtx_);
                        cv_.wait(lock, [this] { return stop_ || !tasks_.empty(); });
                        if (stop_ && tasks_.empty()) return;
                        task = std::move(tasks_.front());
                        tasks_.pop();
                    }
                    task();
                }
            });
        }
    }

    void submit(std::function<void()> task) {
        {
            std::lock_guard<std::mutex> lock(mtx_);
            tasks_.push(std::move(task));
        }
        cv_.notify_one();
    }

    ~ThreadPool() {
        {
            std::lock_guard<std::mutex> lock(mtx_);
            stop_ = true;
        }
        cv_.notify_all();
        for (auto& t : workers_) t.join();
    }

private:
    std::vector<std::thread> workers_;
    std::queue<std::function<void()>> tasks_;
    std::mutex mtx_;
    std::condition_variable cv_;
    bool stop_;
};

int main() {
    ThreadPool pool(4);
    for (int i = 0; i < 8; ++i) {
        pool.submit([i] {
            std::cout << "任务 " << i << " 在线程 "
                      << std::this_thread::get_id() << " 执行\n";
        });
    }
    return 0;
}

// s,


def min_palindrome_cover(s: str) -> int:
    n = len(s)
    if n == 0:
        return 0

    # 1. 预处理：以每个位置为中心，向两边扩展，记录每个左端点能到达的最远右端点
    #    max_right[l] = 所有以 l 为左端点的回文子串中，最大的右端点
    max_right = [i for i in range(n)]  # 至少单个字符自己是回文

    # 奇数长度回文：中心是一个字符
    for c in range(n):
        l, r = c, c
        while l >= 0 and r < n and s[l] == s[r]:
            max_right[l] = max(max_right[l], r)
            l -= 1
            r += 1

    # 偶数长度回文：中心在两个字符之间
    for c in range(n - 1):
        l, r = c, c + 1
        while l >= 0 and r < n and s[l] == s[r]:
            max_right[l] = max(max_right[l], r)
            l -= 1
            r += 1

    # 2. 贪心做区间覆盖
    count = 0
    covered = -1          # 已覆盖到的最右位置
    i = 0                 # 扫描左端点
    while covered < n - 1:
        best = covered
        # 所有左端点 <= covered+1 的区间都可以作为下一步的起点
        while i <= covered + 1 and i < n:
            best = max(best, max_right[i])
            i += 1
        if best == covered:      # 无法再推进（理论上不会发生，单字符总能覆盖）
            return -1
        covered = best
        count += 1

    return count
