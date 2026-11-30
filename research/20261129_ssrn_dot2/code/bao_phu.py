"""Bang bao phu: 212 'Predictor' trong danh muc Chen & Zimmermann (SSRN 3604626, ban GitHub OpenSourceAP/CrossSection).
Doc SignalDoc.csv (duong dan truyen vao), ghi out/BAO_PHU_212_chien_luoc.csv."""
import sys, pandas as pd

EXACT = ("IntMom LRreversal MRreversal Mom12m Mom6m Mom12mOffSeason MomOffSeason MomOffSeason06YrPlus MomSeason "
         "MomSeason06YrPlus MomSeasonShort MomRev MaxRet ReturnSkew STreversal High52 CoskewACX Coskewness Beta BetaFP "
         "DolVol Illiquidity VolSD VolumeTrend PriceDelayRsq PriceDelaySlope PriceDelayTstat TrendFactor BidAskSpread "
         "RealizedVol IdioVolAHT").split()
APPROX = {"IdioVol3F": "dùng mô hình thị trường (CAPM) thay 3 nhân tố Fama-French (thiếu vốn hóa, giá trị sổ sách)",
          "ReturnSkew3F": "CAPM thay 3 nhân tố", "ResidualMomentum": "CAPM thay 3 nhân tố",
          "FirmAge": "tuổi = số tháng từ phiên đầu tiên trong dữ liệu (mã lên sàn trước 2006–2007 bị cắt)",
          "FirmAgeMom": "tuổi như FirmAge", "BetaTailRisk": "hồi quy 60 tháng thay 120 tháng (dữ liệu từ 2008)",
          "BetaLiquidityPS": "nhân tố thanh khoản tự dựng từ Amihud toàn thị trường thay số liệu Pastor-Stambaugh (Mỹ)",
          "IndIPO": "ngày IPO = phiên đầu tiên trong dữ liệu"}
BY_DATA = {"Accounting": "cần báo cáo tài chính", "Analyst": "cần dự báo của chuyên viên phân tích",
           "Options": "VN chưa có quyền chọn cổ phiếu", "13F": "cần dữ liệu sở hữu của quỹ (13F Mỹ)"}
OTHER = {'AgeIPO': 'cần năm thành lập', 'AnnouncementReturn': 'cần ngày công bố KQKD', 'CitationsRD': 'cần R&D, bằng sáng chế',
         'CustomerMomentum': 'cần dữ liệu khách hàng chính',
         'DivInit': 'lịch sử cổ tức chỉ từ cuối 2016 và thiếu (~50 sự kiện gần nhất/mã)', 'DivOmit': 'như DivInit',
         'DivSeason': 'như DivInit', 'ExchSwitch': 'không có ngày chuyển sàn', 'Governance': 'cần chỉ số quản trị',
         'Herf': 'cần mã ngành + doanh thu', 'HerfAsset': 'cần mã ngành + tài sản', 'HerfBE': 'cần mã ngành + vốn chủ',
         'IndMom': 'không có mã ngành', 'IndRetBig': 'không có mã ngành + vốn hóa', 'Mom6mJunk': 'cần xếp hạng tín nhiệm',
         'MomOffSeason11YrPlus': 'cần ≥ 15 năm lịch sử', 'MomOffSeason16YrPlus': 'cần ≥ 20 năm',
         'MomSeason11YrPlus': 'cần ≥ 15 năm', 'MomSeason16YrPlus': 'cần ≥ 20 năm',
         'MomVol': 'cần số cổ phiếu lưu hành (vòng quay)', 'PatentsRD': 'cần bằng sáng chế',
         'Price': 'giá đã điều chỉnh làm sai giá danh nghĩa quá khứ', 'ProbInformedTrading': 'cần lệnh mua/bán chủ động',
         'RDIPO': 'cần R&D', 'ShareVol': 'cần số cổ phiếu lưu hành', 'ShortInterest': 'VN không cho bán khống',
         'Size': 'cần số cổ phiếu lưu hành (vốn hóa)', 'Spinoff': 'cần dữ liệu tách công ty', 'VolMkt': 'cần vốn hóa',
         'betaVIX': 'VN không có chỉ số biến động kiểu VIX', 'hire': 'cần số nhân viên',
         'iomom_cust': 'cần bảng cân đối liên ngành', 'iomom_supp': 'cần bảng cân đối liên ngành',
         'retConglomerate': 'cần dữ liệu mảng kinh doanh', 'sinAlgo': 'cần mã ngành chi tiết', 'std_turn': 'cần số cổ phiếu lưu hành',
         'zerotrade12M': 'dữ liệu đã bỏ phiên không giao dịch; rổ ≥1 tỷ gần như không có phiên 0',
         'zerotrade1M': 'như zerotrade12M', 'zerotrade6M': 'như zerotrade12M'}
DOT1 = {"STreversal": "A (REV)", "MaxRet": "B (MAX20)", "RealizedVol": "B (LV60, gần)", "Mom12m": "C", "Mom6m": "C",
        "ResidualMomentum": "D (gần)", "MomSeason": "H (năm 1–5, gần)", "High52": "chiến lược chuẩn hiện hành"}

if __name__ == "__main__":
    d = pd.read_csv(sys.argv[1]); p = d[d["Cat.Signal"] == "Predictor"]
    rows = []
    for _, r in p.iterrows():
        a, cat = r["Acronym"], r["Cat.Data"]
        if a in EXACT: st, why = "THỬ – đúng định nghĩa", ""
        elif a in APPROX: st, why = "THỬ – gần đúng", APPROX[a]
        elif cat in BY_DATA: st, why = "KHÔNG THỬ ĐƯỢC", BY_DATA[cat]
        else: st, why = "KHÔNG THỬ ĐƯỢC", OTHER[a]
        rows.append(dict(ma=a, nhom_du_lieu=cat, tac_gia=r["Authors"], nam=r["Year"], mo_ta=r["LongDescription"],
                         chieu=int(r["Sign"]), trang_thai=st, ly_do=why, da_thu_dot1=DOT1.get(a, "")))
    T = pd.DataFrame(rows)
    T.to_csv(sys.argv[2], index=False)
    print(T.trang_thai.value_counts().to_string()); print(pd.crosstab(T.nhom_du_lieu, T.trang_thai).to_string())
