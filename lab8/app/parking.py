class ParkingFeeCalculator:
    MAX_MINUTES = 1440  # 24 hours
    DAILY_CAP = 40      # MAD

    def fee(self, minutes):
        if minutes < 0 or minutes > self.MAX_MINUTES:
            raise ValueError("Duration must be between 0 and 1440 minutes")
        if minutes <= 15:
            return 0
        fee = 5
        if minutes > 60:
            extra_hours = (minutes - 60 + 59) // 60  # each started hour
            fee += 3 * extra_hours
        return min(fee, self.DAILY_CAP)
